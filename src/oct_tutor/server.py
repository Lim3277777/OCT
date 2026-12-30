"""OCT stdio interface. No probes, file access or graphics at startup."""

from mcp.server import MCPServer

from .chemistry import check_step, inspect_structure, parse, verify
from .explain import explain_mechanism
from .layout import layout
from .render import deliver

server = MCPServer(
    "OCT · Organic Chemistry Tutor",
    instructions=(
        "Address the student's own question in their language. Keep the printed task separate "
        "from any follow-up. Use direct prose and descriptive headings without invented dialogue. "
        "For a hint, stop before the answer. For a full mechanism, retain the skeleton, show "
        "intermediates and proton transfers, and explain why "
        "the indicated bonds change. Keep the final product visible in any summary. "
        "Check preview_engine before naming a renderer. A balanced proposal alone cannot "
        "establish a pathway."
    ),
)
server.tool()(inspect_structure)
server.tool()(check_step)
server.tool()(explain_mechanism)


@server.tool()
def draw_structure(smiles: str, output: str) -> dict[str, object]:
    """Draw just the supplied structures, including ions, with no answer or arrow overlay. Write one new absolute .cdxml or .png file."""
    return deliver(layout(parse(smiles)), output)


@server.tool()
def draw_step(before: str, after: str, moves: list[str], output: str) -> dict[str, object]:
    """Draw all simultaneous electron-pair arrows over the starting structures after checking the proposed product. Write one new absolute .cdxml or .png file. Example moves are 1>1-2 and 2-3>3."""
    step = verify(before, after, moves)
    return deliver(layout(step.before, step.arrows), output)


def main():
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
