from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from brewpage_client import BrewPageError, summary, upload_file


class UploadFileTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        source = tool_parameters.get("file")
        if source is None:
            raise BrewPageError("File is missing. Pass a file from an earlier step.")
        name = tool_parameters.get("filename") or source.filename
        out = upload_file(
            source.blob,
            name,
            source.mime_type,
            tool_parameters.get("visibility"),
            tool_parameters.get("ttl"),
            self.runtime.credentials.get("owner_token"),
        )
        yield self.create_text_message(summary(out))
        yield self.create_json_message(out)
        for name, value in out.items():
            yield self.create_variable_message(name, value)
