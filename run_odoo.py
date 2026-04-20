import runpy
import sys

sys.argv = [
    '/home/eluza/odoo_dev/odoo/odoo-bin',
    '-c', '/home/eluza/odoo_dev/config/odoo.conf'
]

runpy.run_path('/home/eluza/odoo_dev/odoo/odoo-bin', run_name='__main__')
