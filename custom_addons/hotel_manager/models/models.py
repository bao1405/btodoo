from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

class HotelCustomer(models.Model):
    _name = 'hotel.customer'
    _description = 'Khách hàng'
    _order = 'name'

    name = fields.Char(string='Tên khách hàng', required=True)
    identity_card = fields.Char(string='Số CMND/CCCD', help='Số chứng minh nhân dân hoặc căn cước công dân')
    phone = fields.Char(string='Số điện thoại')
    
    # Quan hệ ngược (tùy chọn - để xem lịch sử đặt phòng)
    booking_ids = fields.One2many('hotel.booking', 'customer_id', string='Lịch sử đặt phòng')
    
    _sql_constraints = [
        ('identity_card_unique', 'UNIQUE(identity_card)', 'Số CMND/CCCD đã tồn tại!'),
    ]

class HotelBooking(models.Model):
    _name = 'hotel.booking'
    _description = 'Phiếu Đặt phòng'
    _order = 'check_in desc, code'

    code = fields.Char(string='Mã booking', help='Mã đặt phòng (tự nhập)')
    check_in = fields.Date(string='Ngày nhận phòng', required=True, default=fields.Date.today)
    check_out = fields.Date(string='Ngày trả phòng', required=True)
    duration = fields.Integer(string='Số đêm lưu trú', compute='_compute_duration', store=True, readonly=True)
    total_amount = fields.Integer(string='Tổng thành tiền', compute='_compute_total_amount', store=True, readonly=True)
    state = fields.Selection(
        string='Trạng thái',
        selection=[
            ('draft', 'Nháp'),
            ('confirmed', 'Đã xác nhận'),
            ('done', 'Hoàn thành')
        ],
        default='draft',
        required=True
    )
    
    # Quan hệ
    customer_id = fields.Many2one('hotel.customer', string='Khách hàng', required=True)
    room_id = fields.Many2one('hotel.room', string='Phòng', required=True)
    service_ids = fields.Many2many('hotel.service', string='Dịch vụ thêm')
    
    @api.depends('check_in', 'check_out')
    def _compute_duration(self):
        """Tính số đêm lưu trú"""
        for record in self:
            if record.check_in and record.check_out:
                delta = record.check_out - record.check_in
                record.duration = delta.days if delta.days > 0 else 0
            else:
                record.duration = 0
    
    @api.depends('room_id', 'duration', 'service_ids')
    def _compute_total_amount(self):
        """Tính tổng thành tiền: (Giá phòng * Số đêm) + Tổng tiền dịch vụ"""
        for record in self:
            total = 0
            # Tiền phòng
            if record.room_id and record.duration:
                total += record.room_id.price_per_night * record.duration
            # Tiền dịch vụ
            if record.service_ids:
                total += sum(record.service_ids.mapped('price'))
            record.total_amount = total
    
    @api.onchange('check_in')
    def _onchange_check_in(self):
        """Tự động điền ngày trả phòng = ngày nhận + 1 ngày"""
        if self.check_in:
            check_in_date = fields.Date.from_string(self.check_in) if isinstance(self.check_in, str) else self.check_in
            self.check_out = check_in_date + relativedelta(days=1)
    
    @api.onchange('room_id')
    def _onchange_room_id(self):
        """Cảnh báo nếu phòng đang bảo trì"""
        if self.room_id and self.room_id.status == 'maintenance':
            return {
                'warning': {
                    'title': 'Cảnh báo',
                    'message': 'Phòng này đang bảo trì, vui lòng chọn phòng khác!'
                }
            }
    
    @api.constrains('check_in', 'check_out')
    def _check_dates(self):
        """Kiểm tra ngày trả phải lớn hơn ngày nhận"""
        for record in self:
            if record.check_in and record.check_out:
                if record.check_out <= record.check_in:
                    raise ValidationError('Ngày trả phòng không hợp lệ!')
    
    @api.constrains('room_id')
    def _check_room_status(self):
        """Chặn đặt phòng đang có người ở"""
        for record in self:
            if record.room_id and record.room_id.status == 'occupied':
                raise ValidationError('Phòng này đang có khách ở!')

class HotelRoom(models.Model):
    _name = 'hotel.room'
    _description = 'Phòng Khách sạn'
    _order = 'name'

    name = fields.Char(string='Số phòng', required=True, help='VD: P101, P205')
    floor = fields.Integer(string='Tầng', help='Tầng của phòng')
    price_per_night = fields.Integer(string='Giá thuê 1 đêm', required=True, default=0)
    status = fields.Selection(
        string='Trạng thái',
        selection=[
            ('available', 'Trống'),
            ('occupied', 'Đang ở'),
            ('maintenance', 'Bảo trì')
        ],
        default='available',
        required=True
    )
    
    # Quan hệ
    type_id = fields.Many2one('hotel.room.type', string='Loại phòng', required=True)
    
    # Quan hệ ngược
    booking_ids = fields.One2many('hotel.booking', 'room_id', string='Lịch sử đặt phòng')
    
    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Số phòng đã tồn tại!'),
        ('price_positive', 'CHECK(price_per_night > 0)', 'Giá phòng phải lớn hơn 0!'),
    ]


class HotelRoomType(models.Model):
    _name = 'hotel.room.type'
    _description = 'Loại Phòng Khách sạn'
    _order = 'name'

    name = fields.Char(string='Tên loại phòng', required=True, help='VD: Single, Double, VIP')
    code = fields.Char(string='Mã loại', help='Mã định danh loại phòng')
    
    # Quan hệ ngược
    room_ids = fields.One2many('hotel.room', 'type_id', string='Danh sách phòng')

class HotelService(models.Model):
    _name = 'hotel.service'
    _description = 'Dịch vụ đi kèm'
    _order = 'name'

    name = fields.Char(string='Tên dịch vụ', required=True, help='VD: Ăn sáng, Spa, Giặt ủi')
    price = fields.Integer(string='Giá dịch vụ', required=True, default=0, help='Giá của dịch vụ')
    
    _sql_constraints = [
        ('price_positive', 'CHECK(price > 0)', 'Giá dịch vụ phải lớn hơn 0!'),
    ]