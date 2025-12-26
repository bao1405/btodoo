# -*- coding: utf-8 -*-
# from odoo import http


# class BusTicket(http.Controller):
#     @http.route('/bus_ticket/bus_ticket', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/bus_ticket/bus_ticket/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('bus_ticket.listing', {
#             'root': '/bus_ticket/bus_ticket',
#             'objects': http.request.env['bus_ticket.bus_ticket'].search([]),
#         })

#     @http.route('/bus_ticket/bus_ticket/objects/<model("bus_ticket.bus_ticket"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('bus_ticket.object', {
#             'object': obj
#         })

