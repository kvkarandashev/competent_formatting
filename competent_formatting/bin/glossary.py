"""``cf_glossary``: render a JSON glossary as a sorted LaTeX list."""

import os

import click

from ..glossary import ENVIRONMENT, GlossaryError, glossary_latex, load_entries


@click.command()
@click.argument("filename")
@click.option("--output", "-o", default=None, help="Write here instead of to stdout.")
@click.option(
    "--environment", default=ENVIRONMENT, show_default=True, help="The list environment."
)
@click.option(
    "--options",
    default=None,
    help="The environment's optional argument, e.g. 'style=nextline,leftmargin=2em' (enumitem).",
)
def main(filename, output, environment, options):
    """
    Render the glossary in JSON file FILENAME as a LaTeX list, sorted alphabetically.

    FILENAME holds a list of {"term": ..., "description": ...} objects in any order; both are
    LaTeX source. An entry is sorted by its term without the LaTeX markup, ignoring case, or by
    its optional "sort" string. \\input the output where the glossary belongs. As a cf_view
    pre-compile hook (--pre_script) it keeps the list current on every recompile.
    """
    try:
        text = glossary_latex(
            load_entries(filename),
            environment=environment,
            options=options,
            source=os.path.basename(filename),
        )
    except OSError as error:
        raise click.ClickException(str(error)) from error
    except GlossaryError as error:
        raise click.ClickException(str(error)) from error
    if output is None:
        click.echo(text, nl=False)
        return
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(text)
