import reflex as rx

config = rx.Config(
    app_name="ibar_my_landing",
    frontend_path="/ibar_my_landing",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)