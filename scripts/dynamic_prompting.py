# Automatic1111 entry point.

from __future__ import annotations

try:
    from sd_dynamic_prompts.dynamic_prompting import Script
except ModuleNotFoundError as err:
    if not err.name or not err.name.startswith("dynamicprompts"):
        raise

    import logging

    import gradio as gr
    import modules.scripts as scripts

    logger = logging.getLogger(__name__)
    logger.warning(
        "Dynamic Prompts disabled because dependency '%s' is missing.",
        err.name,
    )

    class Script(scripts.Script):
        def title(self):
            return "Dynamic Prompts [missing dependency]"

        def show(self, is_img2img):
            return scripts.AlwaysVisible

        def ui(self, is_img2img):
            install_message = None
            try:
                from sd_dynamic_prompts.version_tools import (
                    get_dynamicprompts_install_result,
                )

                install_message = get_dynamicprompts_install_result().message
            except Exception:
                logger.exception("Failed to load dynamicprompts install status")

            message = install_message or (
                "Dynamic Prompts dependency is missing. Please run `install.py` "
                "from the sd-dynamic-prompts extension directory."
            )

            with gr.Group():
                gr.HTML(
                    "<span class=\"warning sddp-warning\">Dynamic Prompts is disabled</span>. "
                    f"{message}",
                )

            return []

        def process(self, p, *args, **kwargs):
            return p

__all__ = ["Script"]
