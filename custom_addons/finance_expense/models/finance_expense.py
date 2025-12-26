from odoo import models, fields, api


class FinanceExpense(models.Model):
    _name = "finance.expense"
    _description = 'Quản lý chi tiêu'
    _order = 'expense_date desc'

    # --- CÁC TRƯỜNG CƠ BẢN ---
    name = fields.Char(string='Nội dung chi tiêu',required=True, help='Ví dụ: Tiếp khách A, Công tác Đà Nẵng')
    amount = fields.Float(string='Số tiền',required=True)
    expense_date = fields.Date(string='Ngày chi',default=fields.Date.context_today,required=True)

    # --- TRƯỜNG SELECTION ---
    expense_type = fields.Selection(string='Loại chi tiêu',
        selection=[
            ('travel', 'Di chuyển'),
            ('food', 'Ăn uống'),
            ('other', 'Khác'),
        ],
        default='travel',required=True)

    # --- TRƯỜNG TRẠNG THÁI ---
    is_paid = fields.Boolean(string='Đã thanh toán?',default=False)

    # --- TRƯỜNG QUẢN LÝ ---
    approval_note = fields.Text(string='Ghi chú duyệt chi',help='Chỉ quản lý mới được xem và chỉnh sửa',groups='real_estate.group_estate_manager')
