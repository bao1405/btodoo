{
    'name': 'Library Management',
    'version': '1.0',
    'summary': 'Simple Library Management System',
    'description': """
Quản lý thư viện:
- Sách
- Tác giả
- Thể loại
- Lịch sử mượn trả
Phân quyền Student / Librarian
    """,
    'category': 'Education',
    'author': 'Your Name',
    'depends': [
        'base',
    ],
    'data': [
        # SECURITY 
        'security/library_groups.xml',
        'security/ir.model.access.csv',

        # VIEWS
        'views/views.xml',
        'views/library_menu.xml',
    ],
    'installable': True,
    'application': True,
}
