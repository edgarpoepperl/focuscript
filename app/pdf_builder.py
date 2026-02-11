# app/pdf_builder.py
# HTML → PDF via Headless Chrome (Playwright)

import os
import asyncio
from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright


env = Environment(
    loader=FileSystemLoader("templates/pdf")
)


async def _render_pdf(html_content: str, output_path: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        await page.set_content(html_content, wait_until="networkidle")

        await page.pdf(
            path=output_path,
            format="A4",
            print_background=True,
            margin={
                "top": "20mm",
                "bottom": "20mm",
                "left": "20mm",
                "right": "20mm"
            }
        )

        await browser.close()


def build_focuscript_pdf(user: dict, chapters: list, output_path: str):
    """
    Baut das focuscript-PDF über echtes Browser-Rendering.
    """

    template = env.get_template("base.html")

    html_content = template.render(
        user=user,
        chapters=chapters
    )

    asyncio.run(_render_pdf(html_content, output_path))

    return output_path
