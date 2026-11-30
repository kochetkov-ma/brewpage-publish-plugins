from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from brewpage_client import BrewPageError, check_owner_token


class BrewPageProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            check_owner_token(credentials.get("owner_token"))
        except BrewPageError as err:
            raise ToolProviderCredentialValidationError(str(err)) from err
