from flask import Flask, render_template, request, jsonify
from data.content import (
    CLI_FLAGS, SLASH_COMMANDS, KEYBOARD_SHORTCUTS,
    HOOKS_DATA, MCP_DATA, SETTINGS_DATA, WORKFLOWS, PROMPT_TIPS,
    CLAUDE_MD_EXAMPLES, SDK_PATTERNS
)

app = Flask(__name__)


def search_all(query):
    q = query.lower()
    results = []

    for item in CLI_FLAGS:
        if q in item['flag'].lower() or q in item['description'].lower():
            results.append({'type': 'CLI Flag', 'title': item['flag'], 'desc': item['description'], 'url': '/cli'})

    for item in SLASH_COMMANDS:
        if q in item['command'].lower() or q in item['description'].lower():
            results.append({'type': 'Slash Command', 'title': item['command'], 'desc': item['description'], 'url': '/slash-commands'})

    for category in KEYBOARD_SHORTCUTS:
        for item in category['shortcuts']:
            if q in item['combo'].lower() or q in item['description'].lower():
                results.append({'type': 'Shortcut', 'title': item['combo'], 'desc': item['description'], 'url': '/shortcuts'})

    for item in WORKFLOWS:
        if q in item['title'].lower() or q in item['description'].lower():
            results.append({'type': 'Workflow', 'title': item['title'], 'desc': item['description'], 'url': '/workflows'})

    for item in PROMPT_TIPS:
        if q in item['title'].lower() or q in item['body'].lower():
            results.append({'type': 'Prompt Tip', 'title': item['title'], 'desc': item['body'][:100] + '...', 'url': '/prompts'})

    return results[:20]


@app.route('/')
def index():
    return render_template('index.html',
                           total_flags=len(CLI_FLAGS),
                           total_commands=len(SLASH_COMMANDS),
                           total_workflows=len(WORKFLOWS))


@app.route('/cli')
def cli():
    return render_template('cli.html', flags=CLI_FLAGS)


@app.route('/shortcuts')
def shortcuts():
    return render_template('shortcuts.html', categories=KEYBOARD_SHORTCUTS)


@app.route('/slash-commands')
def slash_commands():
    return render_template('slash_commands.html', commands=SLASH_COMMANDS)


@app.route('/hooks')
def hooks():
    return render_template('hooks.html', data=HOOKS_DATA)


@app.route('/mcp')
def mcp():
    return render_template('mcp.html', data=MCP_DATA)


@app.route('/settings')
def settings():
    return render_template('settings.html', data=SETTINGS_DATA)


@app.route('/workflows')
def workflows():
    return render_template('workflows.html', workflows=WORKFLOWS)


@app.route('/prompts')
def prompts():
    return render_template('prompts.html', tips=PROMPT_TIPS)


@app.route('/claude-md')
def claude_md():
    return render_template('claude_md.html', examples=CLAUDE_MD_EXAMPLES)


@app.route('/sdk')
def sdk():
    return render_template('sdk.html', patterns=SDK_PATTERNS)


@app.route('/api/search')
def api_search():
    query = request.args.get('q', '').strip()
    if len(query) < 2:
        return jsonify([])
    return jsonify(search_all(query))


if __name__ == '__main__':
    app.run(debug=True, port=5003)
