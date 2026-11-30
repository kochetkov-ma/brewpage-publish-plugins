from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from brewpage_client import publish_page, summary


class PublishPageTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        out = publish_page(
            tool_parameters.get("content"),
            tool_parameters.get("format"),
            tool_parameters.get("title"),
            tool_parameters.get("visibility"),
            tool_parameters.get("ttl"),
            self.runtime.credentials.get("owner_token"),
        )
        yield self.create_text_message(summary(out))
        yield self.create_json_message(out)
        for name, value in out.items():
            yield self.create_variable_message(name, value)
