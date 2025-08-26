def render_html(expression, result, filename="result.html"):
    if isinstance(result, float) and result.is_integer():
        result_str = str(int(result))
    else:
        result_str = str(result)

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Calculator Result</title>
    </head>
    <body>
        <h1>Expression: {expression}</h1>
        <p>Result: {result_str}</p>
    </body>
    </html>
    """

    with open(filename, "w") as f:
        f.write(html_content)
    return f"HTML saved to {filename}"
