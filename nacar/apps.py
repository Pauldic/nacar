"""
nacar Django application initialization.
"""

import logging
from django.apps import AppConfig
from edx_django_utils.plugins import PluginURLs, PluginSettings
from openedx.core.djangoapps.plugins.constants import ProjectType, SettingsType

log = logging.getLogger(__name__)


class NacarConfig(AppConfig):
    """
    Configuration for the nacar Django application.
    """

    name = "nacar"
    label = "nacar"
    verbose_name = "NACAR Learning Plugin"

    plugin_app = {
        PluginURLs.CONFIG: {
            # The three dict attributes literally equate to the following
            # lines of code being injected into edx-platform/lms/urls.py:
            #
            # import adminAction.urls.py
            # url(r"^admin-action/", include((urls, "admin_action"), namespace="admin_action")),
            #
            ProjectType.LMS: {
                PluginURLs.NAMESPACE: name,
                PluginURLs.REGEX: "^admin-action/",
                PluginURLs.RELATIVE_PATH: "urls",
            },
        }
        # This dict causes all constants defined in this settings/common.py and settings.production.py
        # to be injected into edx-platform/lms/envs/common.py and edx-platform/lms/envs/production.py
        # Refer to settings/common.py and settings.production.py for example implementation patterns.
        PluginSettings.CONFIG: {
            ProjectType.LMS: {
                SettingsType.PRODUCTION: {PluginSettings.RELATIVE_PATH: "settings.production"},
                SettingsType.COMMON: {PluginSettings.RELATIVE_PATH: "settings.common"},
            }
        }
    }

    def ready(self):
        log.info(f"{verbose_name} is ready.")