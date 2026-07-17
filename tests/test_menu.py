from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install", "autoinfo_data_link_diagnostics")
class TestAutoinfoDataLinkDiagnosticsMenu(TransactionCase):
    def test_diagnostics_menu_is_registered_under_custom_menu_for_admin_only(self):
        action = self.env.ref(
            "autoinfo_data_link_diagnostics.action_autoinfo_data_link_diagnostics",
            raise_if_not_found=False,
        )
        menu = self.env.ref(
            "autoinfo_data_link_diagnostics.menu_autoinfo_data_link_diagnostics",
            raise_if_not_found=False,
        )

        self.assertTrue(action)
        self.assertTrue(menu)
        self.assertEqual(menu.parent_id, self.env.ref("base.menu_custom"))
        self.assertEqual(menu.action.id, action.id)
        self.assertIn(self.env.ref("base.group_system"), menu.groups_id)
