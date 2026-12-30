"""
Tests for the auth hooks.
"""

# Django
from django.test import RequestFactory

# Alliance Auth
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA Permission Management
from aa_permission_management.auth_hooks import PermissionManagementMenuItem
from aa_permission_management.tests.fixtures.randomise import random_id


class TestPermissionManagementMenuItem(NoSocketsTestCase):
    """
    Tests for the PermissionManagementMenuItem auth hook.
    """

    def setUp(self) -> None:
        """
        Set up test users with and without the required permissions.

        :return:
        """

        super().setUp()

        self.user_with_permission = AuthUtils.create_member(username="Jean-Luc_Picard")

        AuthUtils.add_main_character_2(
            user=self.user_with_permission,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )
        self.user_with_permission = AuthUtils.add_permissions_to_user(
            perms=[
                AuthUtils.get_permission_by_name(
                    perm="aa_permission_management.access_permission_management"
                )
            ],
            user=self.user_with_permission,
        )

        self.user_without_permission = AuthUtils.create_member(
            username="Wesley_Crusher"
        )
        AuthUtils.add_main_character_2(
            user=self.user_without_permission,
            name="Wesley Crusher",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

    def test_renders_menu_item_for_authorized_user(self):
        """
        Test that the menu item is rendered for a user with the required permissions.

        :return:
        :rtype:
        """

        request = RequestFactory().get("/")
        request.user = self.user_with_permission

        menu_item = PermissionManagementMenuItem()
        result = menu_item.render(request)

        self.assertIn("fa-solid fa-list-check", result)
        self.assertIn("Permission Management", result)

    def test_does_not_render_menu_item_for_unauthorized_user(self):
        """
        Test that the menu item is not rendered for a user without the required permissions.

        :return:
        :rtype:
        """

        request = RequestFactory().get("/")
        request.user = self.user_without_permission

        menu_item = PermissionManagementMenuItem()
        result = menu_item.render(request)

        self.assertEqual(result, "")
