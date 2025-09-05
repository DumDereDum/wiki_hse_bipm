import pypandoc

output = pypandoc.convert_file("qa_page.wiki", "rst", format="mediawiki")
with open("docs/qa_page.rst", "w", encoding="utf-8") as f:
    f.write(output)
