# -*- coding: utf-8 -*-

from odoo import models, fields, api


class library_management(models.Model):
    _name = 'library_management.library_management'
    _description = 'library_management.library_management'

    name = fields.Char()
    value = fields.Integer()
    value2 = fields.Float(compute="_value_pc", store=True)
    description = fields.Text()

    @api.depends('value')
    def _value_pc(self):
        for record in self:
            record.value2 = float(record.value) / 100

class LibraryLoan(models.Model):
    _name = 'library.loan'
    _description = 'Lịch sử mượn sách'

    borrower_name = fields.Char(string='Người mượn', required=True)
    borrow_date = fields.Date(
        string='Ngày mượn',
        default=fields.Date.today
    )
    return_date = fields.Date(string='Ngày trả')
    is_returned = fields.Boolean(string='Đã trả')
    book_id = fields.Many2one(
        'library.book',
        string='Sách',
        ondelete='cascade'
    )

class LibraryAuthor(models.Model):
    _name = 'library.author'
    _description = 'Tác giả'
    name = fields.Char(string='Tên tác giả', required=True)
    bio = fields.Text(string='Tiểu sử')
class BookCategory(models.Model):
    _name = 'book.category'
    _description = 'Thể loại sách'
    name = fields.Char(string='Tên thể loại', required=True)
    active = fields.Boolean(default=True)
class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Quản lý Sách'
    _order = 'name'
    name = fields.Char(string='Tên sách', required=True)
    isbn = fields.Char(string='ISBN')
    state = fields.Selection([
        ('draft', 'Mới nhập'),
        ('available', 'Có sẵn'),
        ('borrowed', 'Đang mượn'),
        ('lost', 'Đã mất'),
    ], default='draft', string='Tình trạng')

    condition = fields.Selection([
        ('0', 'Kém'),
        ('1', 'Trung bình'),
        ('2', 'Tốt'),
        ('3', 'Mới'),
    ], string='Độ mới')

    # 🔐 FIELD ACCESS – CHỈ LIBRARIAN
    purchase_price = fields.Integer(string='Giá nhập',groups='library_management.group_librarian')
    category_id = fields.Many2one('library.category',string='Thể loại')
    author_ids = fields.Many2many('library.author',string='Tác giả')
    loan_ids = fields.One2many('library.loan','book_id',string='Lịch sử mượn')
