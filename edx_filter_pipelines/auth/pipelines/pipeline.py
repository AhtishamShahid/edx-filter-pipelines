import logging

from openedx_filters import PipelineStep

logger = logging.getLogger(__name__)


class StopUserRegistrationWithForbiddenUsername(PipelineStep):
    """
    Pipeline step to stop user registration if the username contains a forbidden username.

    """

    def run_filter(self, **kwargs):
        """
        Check if the username is forbidden.
        If it is, raise an error to stop the registration process.

        add config as follows in edx-platform:

        OPEN_EDX_FILTERS_CONFIG = {
            "org.openedx.learning.student.registration.requested.v1": {
                "pipeline": [
                    "edx_filter_pipelines.auth.pipelines.pipeline.StopUserRegistrationWithForbiddenUsername"
                ],
                'extra_config': {
                    "forbidden_usernames": ['admin', 'test', 'staff']
                },
                "fail_silently": False
            },

        }
        """
        # @todo add same for first name and last name
        forbidden_usernames = self.extra_config.get('forbidden_usernames', [])
        for forbidden_username in forbidden_usernames:
            if forbidden_username in kwargs['username']:
                logger.info(
                    f"Username '{kwargs['username']}' contains a forbidden name: '{forbidden_username}'."
                )
                raise ValueError(f"Username '{''}' contains a forbidden name: '{forbidden_username}'.")
