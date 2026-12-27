import html


async def get_source_channel_footer(message):
    """Return a safely escaped source-channel footer for a copied message."""
    try:
        chat = await message.get_chat()
    except Exception:
        chat = None

    if chat is None:
        return ""

    name = getattr(chat, "title", None)
    if not name:
        username = getattr(chat, "username", None)
        if username:
            name = f"@{username}"

    if not name:
        first_name = getattr(chat, "first_name", None)
        last_name = getattr(chat, "last_name", None)
        name = " ".join(part for part in (first_name, last_name) if part)

    if not name:
        return ""

    return f"\\n\\n📢 کانال: {html.escape(str(name))}"
