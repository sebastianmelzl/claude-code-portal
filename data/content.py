CLI_FLAGS = [
    {
        'flag': 'claude',
        'short': None,
        'description': 'Startet eine interaktive REPL-Session',
        'example': 'claude',
        'category': 'Basis',
        'note': 'Der Standard-Einstiegspunkt. Liest CLAUDE.md automatisch ein.',
    },
    {
        'flag': 'claude "prompt"',
        'short': None,
        'description': 'Startet eine Session mit einem initialen Prompt',
        'example': 'claude "Erkläre mir diesen Code"',
        'category': 'Basis',
        'note': None,
    },
    {
        'flag': '--print / -p',
        'short': '-p',
        'description': 'Nicht-interaktiver Modus: Ausgabe direkt auf stdout, kein REPL',
        'example': 'claude -p "Schreibe einen Commit-Message für git diff"',
        'category': 'Ausgabe',
        'note': 'Ideal für Shell-Scripting und Piping. Kombinierbar mit --output-format.',
    },
    {
        'flag': '--output-format',
        'short': None,
        'description': 'Format der Ausgabe: text (default), json, stream-json',
        'example': 'claude -p "list files" --output-format json',
        'category': 'Ausgabe',
        'note': 'json gibt ein strukturiertes JSON-Objekt zurück. stream-json streamt Tokens als JSON-Lines.',
    },
    {
        'flag': '--continue / -c',
        'short': '-c',
        'description': 'Setzt die zuletzt aktive Konversation fort',
        'example': 'claude --continue',
        'category': 'Session',
        'note': 'Praktisch nach einem versehentlichen Exit.',
    },
    {
        'flag': '--resume',
        'short': None,
        'description': 'Setzt eine spezifische Konversation anhand ihrer ID fort',
        'example': 'claude --resume abc123',
        'category': 'Session',
        'note': 'IDs findest du in ~/.claude/conversations/',
    },
    {
        'flag': '--model / -m',
        'short': '-m',
        'description': 'Wählt das zu verwendende Claude-Modell',
        'example': 'claude --model claude-opus-4-7',
        'category': 'Modell',
        'note': 'Überschreibt den Wert aus settings.json für diese Session.',
    },
    {
        'flag': '--dangerously-skip-permissions',
        'short': None,
        'description': 'Überspringt alle Berechtigungsabfragen (VORSICHT!)',
        'example': 'claude --dangerously-skip-permissions',
        'category': 'Berechtigungen',
        'note': 'Nur in vertrauenswürdigen, isolierten Umgebungen verwenden (z.B. CI/CD). Kein interaktiver Sicherheitscheck.',
    },
    {
        'flag': '--allowedTools',
        'short': None,
        'description': 'Komma-getrennte Liste erlaubter Tools für diese Session',
        'example': 'claude --allowedTools "Bash,Read,Write"',
        'category': 'Berechtigungen',
        'note': 'Schränkt Claude auf definierte Tools ein.',
    },
    {
        'flag': '--disallowedTools',
        'short': None,
        'description': 'Komma-getrennte Liste verbotener Tools',
        'example': 'claude --disallowedTools "Bash"',
        'category': 'Berechtigungen',
        'note': None,
    },
    {
        'flag': '--system-prompt',
        'short': None,
        'description': 'Ersetzt den Standard-System-Prompt vollständig',
        'example': 'claude --system-prompt "Du bist ein Python-Experte"',
        'category': 'Prompt',
        'note': 'Überschreibt CLAUDE.md-Inhalte nicht, sondern ergänzt sie.',
    },
    {
        'flag': '--append-system-prompt',
        'short': None,
        'description': 'Hängt Text an den bestehenden System-Prompt an',
        'example': 'claude --append-system-prompt "Antworte immer auf Deutsch"',
        'category': 'Prompt',
        'note': 'Gut um projektweite Anweisungen zu ergänzen ohne den Basis-Prompt zu ersetzen.',
    },
    {
        'flag': '--max-turns',
        'short': None,
        'description': 'Begrenzt die Anzahl der Turns im nicht-interaktiven Modus',
        'example': 'claude -p "baue das feature" --max-turns 10',
        'category': 'Session',
        'note': 'Schützt vor unkontrollierten langen Agent-Läufen.',
    },
    {
        'flag': '--add-dir',
        'short': None,
        'description': 'Fügt ein zusätzliches Verzeichnis zum Arbeitskontext hinzu',
        'example': 'claude --add-dir /pfad/zum/shared-repo',
        'category': 'Kontext',
        'note': 'Nützlich wenn Claude mehrere Repos gleichzeitig kennen soll.',
    },
    {
        'flag': '--verbose',
        'short': None,
        'description': 'Zeigt detaillierte Debug-Ausgaben',
        'example': 'claude --verbose',
        'category': 'Debug',
        'note': None,
    },
    {
        'flag': '--no-stream',
        'short': None,
        'description': 'Deaktiviert Streaming, wartet auf vollständige Antwort',
        'example': 'claude -p "query" --no-stream',
        'category': 'Ausgabe',
        'note': None,
    },
    {
        'flag': '--input-format',
        'short': None,
        'description': 'Format des Inputs: text (default) oder stream-json',
        'example': 'echo \'{"role":"user","content":"Hallo"}\' | claude --input-format stream-json -p',
        'category': 'Eingabe',
        'note': 'Ermöglicht programmatischen Input über stdin.',
    },
    {
        'flag': 'claude config',
        'short': None,
        'description': 'Unterbefehl für Konfigurationsverwaltung',
        'example': 'claude config set model claude-opus-4-7',
        'category': 'Config',
        'note': 'Subcommands: get, set, list, add, remove',
    },
    {
        'flag': 'claude doctor',
        'short': None,
        'description': 'Führt Diagnose durch und prüft Installation',
        'example': 'claude doctor',
        'category': 'Debug',
        'note': 'Hilfreich bei Problemen mit der Installation oder Authentifizierung.',
    },
    {
        'flag': 'claude update',
        'short': None,
        'description': 'Aktualisiert Claude Code auf die neueste Version',
        'example': 'claude update',
        'category': 'Basis',
        'note': None,
    },
    {
        'flag': 'claude mcp',
        'short': None,
        'description': 'Verwaltet MCP-Server (add, remove, list, get)',
        'example': 'claude mcp add my-server -- npx my-mcp-server',
        'category': 'MCP',
        'note': 'Subcommands: add, remove, list, get, add-json, reset-project-choices',
    },
    {
        'flag': '--version',
        'short': None,
        'description': 'Zeigt die installierte Version an',
        'example': 'claude --version',
        'category': 'Basis',
        'note': None,
    },
    {
        'flag': '--help / -h',
        'short': '-h',
        'description': 'Zeigt die Hilfeseite mit allen Optionen',
        'example': 'claude --help',
        'category': 'Basis',
        'note': None,
    },
]

SLASH_COMMANDS = [
    {
        'command': '/help',
        'args': None,
        'description': 'Zeigt die Hilfeseite mit verfügbaren Slash-Commands',
        'category': 'Allgemein',
        'example': '/help',
        'tip': None,
    },
    {
        'command': '/clear',
        'args': None,
        'description': 'Löscht den gesamten Konversationsverlauf (neuer Context)',
        'category': 'Session',
        'example': '/clear',
        'tip': 'Gut zum Starten einer neuen Aufgabe ohne alten Kontext.',
    },
    {
        'command': '/compact',
        'args': '[Fokus-Anweisungen]',
        'description': 'Komprimiert die Konversation um Tokens zu sparen, mit optionalen Fokus-Hinweisen',
        'category': 'Session',
        'example': '/compact Fokussiere auf den Auth-Bugfix',
        'tip': 'Nutze dies wenn der Kontext voll wird aber du die Session nicht neu starten willst.',
    },
    {
        'command': '/config',
        'args': None,
        'description': 'Öffnet die interaktive Konfigurationsoberfläche',
        'category': 'Config',
        'example': '/config',
        'tip': None,
    },
    {
        'command': '/cost',
        'args': None,
        'description': 'Zeigt den Tokenverbrauch und die Kosten der aktuellen Session',
        'category': 'Session',
        'example': '/cost',
        'tip': 'Wichtig für kostenbewusstes Arbeiten mit teuren Modellen.',
    },
    {
        'command': '/doctor',
        'args': None,
        'description': 'Führt Diagnose durch: Verbindung, Auth, Tool-Verfügbarkeit',
        'category': 'Debug',
        'example': '/doctor',
        'tip': None,
    },
    {
        'command': '/exit',
        'args': None,
        'description': 'Beendet Claude Code (auch: /quit)',
        'category': 'Allgemein',
        'example': '/exit',
        'tip': 'Alternativ: Ctrl+D',
    },
    {
        'command': '/feedback',
        'args': None,
        'description': 'Öffnet das Feedback-Formular für Anthropic',
        'category': 'Allgemein',
        'example': '/feedback',
        'tip': None,
    },
    {
        'command': '/init',
        'args': None,
        'description': 'Initialisiert eine CLAUDE.md-Datei für das aktuelle Projekt',
        'category': 'Projekt',
        'example': '/init',
        'tip': 'Claude analysiert das Projekt und schreibt eine passende CLAUDE.md automatisch.',
    },
    {
        'command': '/login',
        'args': None,
        'description': 'Authentifiziert dich bei Anthropic / Claude.ai',
        'category': 'Auth',
        'example': '/login',
        'tip': None,
    },
    {
        'command': '/logout',
        'args': None,
        'description': 'Meldet dich ab und löscht die lokalen Credentials',
        'category': 'Auth',
        'example': '/logout',
        'tip': None,
    },
    {
        'command': '/memory',
        'args': None,
        'description': 'Öffnet die Memory-Dateien im Editor zur manuellen Bearbeitung',
        'category': 'Memory',
        'example': '/memory',
        'tip': 'Permanenter Speicher der über Sessions hinweg bestehen bleibt.',
    },
    {
        'command': '/mcp',
        'args': None,
        'description': 'Zeigt verbundene MCP-Server, ihren Status und verfügbare Tools',
        'category': 'MCP',
        'example': '/mcp',
        'tip': None,
    },
    {
        'command': '/model',
        'args': '[model-id]',
        'description': 'Wechselt das Modell für die aktuelle Session',
        'category': 'Config',
        'example': '/model claude-opus-4-7',
        'tip': 'Ohne Argument: zeigt aktuelles Modell. Mit Argument: wechselt sofort.',
    },
    {
        'command': '/permissions',
        'args': None,
        'description': 'Zeigt alle aktuell gesetzten Tool-Berechtigungen',
        'category': 'Sicherheit',
        'example': '/permissions',
        'tip': None,
    },
    {
        'command': '/pr_comments',
        'args': None,
        'description': 'Lädt Kommentare vom aktuellen GitHub Pull Request in den Kontext',
        'category': 'Git',
        'example': '/pr_comments',
        'tip': 'Erfordert gh CLI. Gut um Review-Feedback direkt zu adressieren.',
    },
    {
        'command': '/release_notes',
        'args': None,
        'description': 'Zeigt die Release Notes der installierten Version',
        'category': 'Allgemein',
        'example': '/release_notes',
        'tip': None,
    },
    {
        'command': '/review',
        'args': None,
        'description': 'Lässt Claude den aktuellen Branch / die Änderungen reviewen',
        'category': 'Git',
        'example': '/review',
        'tip': 'Führt eine vollständige Code-Review der Änderungen seit main durch.',
    },
    {
        'command': '/status',
        'args': None,
        'description': 'Zeigt Account-Status, Limits und Subscription-Info',
        'category': 'Account',
        'example': '/status',
        'tip': None,
    },
    {
        'command': '/terminal-setup',
        'args': None,
        'description': 'Führt durch die optimale Terminal-Konfiguration für Claude Code',
        'category': 'Setup',
        'example': '/terminal-setup',
        'tip': 'Empfehlenswert für Ersteinrichtung. Konfiguriert Farben, Fonts, Shell-Integration.',
    },
    {
        'command': '/vim',
        'args': None,
        'description': 'Aktiviert/deaktiviert Vim-Keybindings im Input',
        'category': 'Config',
        'example': '/vim',
        'tip': 'Für Vim-Nutzer: ermöglicht Modal-Editing beim Eingeben von Prompts.',
    },
    {
        'command': '/fast',
        'args': None,
        'description': 'Aktiviert Fast Mode mit Claude Opus 4.6 für schnellere Ausgabe',
        'category': 'Config',
        'example': '/fast',
        'tip': 'Schnellere Tokens mit Opus 4.6 statt dem Standard-Modell. Toggle.',
    },
    {
        'command': '/think',
        'args': None,
        'description': 'Aktiviert Extended Thinking für komplexe Problemlösungen',
        'category': 'Config',
        'example': '/think',
        'tip': 'Claude "denkt" länger vor der Antwort. Für schwierige Architektur- oder Algorithmusfragen.',
    },
]

KEYBOARD_SHORTCUTS = [
    {
        'category': 'Eingabe & Navigation',
        'shortcuts': [
            {'combo': 'Shift + Enter', 'description': 'Neue Zeile einfügen (Multiline-Input)'},
            {'combo': '↑ / ↓', 'description': 'Durch den Eingabeverlauf navigieren'},
            {'combo': 'Ctrl + R', 'description': 'Verlauf rückwärts durchsuchen (shell-abhängig)'},
            {'combo': 'Tab', 'description': 'Autovervollständigung aktivieren'},
            {'combo': 'Escape', 'description': 'Aktuelle Eingabe abbrechen / Vim-Insert-Mode verlassen'},
            {'combo': '\\', 'description': 'Am Zeilenende: Neue Zeile im Multiline-Modus'},
        ]
    },
    {
        'category': 'Session-Kontrolle',
        'shortcuts': [
            {'combo': 'Ctrl + C', 'description': 'Laufende Generierung abbrechen'},
            {'combo': 'Ctrl + D', 'description': 'Claude Code beenden (EOF)'},
            {'combo': 'Ctrl + L', 'description': 'Terminal-Bildschirm löschen (nicht den Kontext)'},
            {'combo': 'Ctrl + Z', 'description': 'Prozess in den Hintergrund senden (fg zum Fortsetzen)'},
        ]
    },
    {
        'category': 'Vim-Mode (nach /vim)',
        'shortcuts': [
            {'combo': 'Escape', 'description': 'Normal-Mode aktivieren'},
            {'combo': 'i', 'description': 'Insert-Mode aktivieren'},
            {'combo': 'a', 'description': 'Nach Cursor einfügen'},
            {'combo': 'dd', 'description': 'Zeile löschen'},
            {'combo': 'yy', 'description': 'Zeile kopieren'},
            {'combo': 'p', 'description': 'Einfügen'},
            {'combo': 'u', 'description': 'Rückgängig'},
            {'combo': '/text', 'description': 'Text suchen'},
            {'combo': 'w / b', 'description': 'Wort vor / zurück'},
            {'combo': '0 / $', 'description': 'Zeilenanfang / Zeilenende'},
        ]
    },
    {
        'category': 'Terminal-Integration (iTerm2 / Warp)',
        'shortcuts': [
            {'combo': 'Cmd + K', 'description': 'Terminal-Verlauf löschen (macOS)'},
            {'combo': 'Cmd + T', 'description': 'Neuen Tab öffnen'},
            {'combo': 'Cmd + D', 'description': 'Split-Pane (iTerm2)'},
            {'combo': 'Cmd + Shift + H', 'description': 'Verlauf durchsuchen (iTerm2)'},
        ]
    },
]

HOOKS_DATA = {
    'intro': 'Hooks sind Shell-Befehle die Claude Code zu bestimmten Zeitpunkten automatisch ausführt. Sie ermöglichen Automatisierung, Logging, Validierung und Integration in andere Tools.',
    'config_location': '~/.claude/settings.json (global) oder .claude/settings.json (Projekt)',
    'events': [
        {
            'event': 'PreToolUse',
            'description': 'Wird aufgerufen BEVOR ein Tool ausgeführt wird',
            'use_cases': ['Input validieren', 'Logging', 'Tool-Ausführung blockieren (Exit-Code 2)', 'Notification anzeigen'],
            'env_vars': [
                ('CLAUDE_TOOL_NAME', 'Name des aufzurufenden Tools (z.B. "Bash", "Edit")'),
                ('CLAUDE_TOOL_INPUT', 'JSON-String des Tool-Inputs'),
                ('CLAUDE_SESSION_ID', 'Aktuelle Session-ID'),
            ],
            'can_block': True,
        },
        {
            'event': 'PostToolUse',
            'description': 'Wird aufgerufen NACH einem Tool-Aufruf',
            'use_cases': ['Ergebnisse loggen', 'Nachbearbeitung', 'Notifications', 'Audit Trail erstellen'],
            'env_vars': [
                ('CLAUDE_TOOL_NAME', 'Name des aufgerufenen Tools'),
                ('CLAUDE_TOOL_INPUT', 'JSON-String des Inputs'),
                ('CLAUDE_TOOL_RESULT', 'JSON-String des Ergebnisses'),
                ('CLAUDE_SESSION_ID', 'Aktuelle Session-ID'),
            ],
            'can_block': False,
        },
        {
            'event': 'Notification',
            'description': 'Wird aufgerufen wenn Claude eine Benachrichtigung sendet (z.B. bei langen Tasks)',
            'use_cases': ['Desktop-Notifications', 'Sound abspielen', 'Slack/Teams-Benachrichtigung', 'LED-Trigger'],
            'env_vars': [
                ('CLAUDE_NOTIFICATION', 'Der Benachrichtigungstext'),
                ('CLAUDE_SESSION_ID', 'Aktuelle Session-ID'),
            ],
            'can_block': False,
        },
        {
            'event': 'Stop',
            'description': 'Wird aufgerufen wenn der Hauptagent stoppt',
            'use_cases': ['Aufräumarbeiten', 'Abschlussbericht generieren', 'Git-Commit auslösen'],
            'env_vars': [
                ('CLAUDE_SESSION_ID', 'Aktuelle Session-ID'),
                ('CLAUDE_STOP_REASON', 'Grund des Stops (end_turn, max_turns, etc.)'),
            ],
            'can_block': False,
        },
        {
            'event': 'SubagentStop',
            'description': 'Wird aufgerufen wenn ein Sub-Agent stoppt',
            'use_cases': ['Sub-Agent-Ergebnisse aggregieren', 'Logging paralleler Agents'],
            'env_vars': [
                ('CLAUDE_SESSION_ID', 'Session-ID des Sub-Agents'),
                ('CLAUDE_STOP_REASON', 'Grund des Stops'),
            ],
            'can_block': False,
        },
    ],
    'examples': [
        {
            'title': 'Desktop-Notification bei langem Task',
            'description': 'Zeigt eine macOS-Notification wenn Claude eine Benachrichtigung sendet',
            'config': '''{
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e \\"display notification \\"$CLAUDE_NOTIFICATION\\" with title \\"Claude Code\\""
          }
        ]
      }
    ]
  }
}''',
        },
        {
            'title': 'Bash-Befehle loggen',
            'description': 'Schreibt alle Bash-Aufrufe in eine Log-Datei',
            'config': '''{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "echo \\"$(date) BASH: $(echo $CLAUDE_TOOL_INPUT | jq -r .command)\\" >> ~/claude-bash.log"
          }
        ]
      }
    ]
  }
}''',
        },
        {
            'title': 'Bestimmte Bash-Befehle blockieren',
            'description': 'Verhindert rm -rf mit Exit-Code 2 (blockiert Tool-Ausführung)',
            'config': '''{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "if echo \\"$CLAUDE_TOOL_INPUT\\" | jq -r .command | grep -q \\"rm -rf\\"; then exit 2; fi"
          }
        ]
      }
    ]
  }
}''',
        },
        {
            'title': 'Auto-Commit nach Stop',
            'description': 'Erstellt automatisch einen Git-Commit wenn Claude fertig ist',
            'config': '''{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "cd $CLAUDE_PROJECT_DIR && git diff --quiet || git add -A && git commit -m \\"Auto-commit by Claude Code session $CLAUDE_SESSION_ID\\""
          }
        ]
      }
    ]
  }
}''',
        },
        {
            'title': 'Sound bei Notification',
            'description': 'Spielt einen System-Sound ab wenn Claude wartet',
            'config': '''{
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "afplay /System/Library/Sounds/Glass.aiff"
          }
        ]
      }
    ]
  }
}''',
        },
    ],
    'matcher_tips': [
        'Leerer String "" oder kein matcher → trifft auf alle Events zu',
        'Exakter Tool-Name (z.B. "Bash") → nur für dieses Tool',
        'Mehrere Hooks pro Event möglich → werden der Reihe nach ausgeführt',
        'PreToolUse mit Exit-Code 2 → blockiert die Tool-Ausführung',
        'Hooks laufen synchron → lange Befehle verzögern Claude',
    ],
}

MCP_DATA = {
    'intro': 'Model Context Protocol (MCP) erweitert Claude Code um externe Tools, APIs und Datenquellen. MCP-Server stellen Tools, Ressourcen und Prompts bereit.',
    'types': [
        {
            'type': 'stdio',
            'description': 'Server läuft als lokaler Prozess, Kommunikation über stdin/stdout',
            'use_case': 'Lokale Tools, Skripte, CLI-basierte Integrationen',
        },
        {
            'type': 'SSE (Server-Sent Events)',
            'description': 'Server läuft als HTTP-Server, Kommunikation über HTTP+SSE',
            'use_case': 'Remote-Server, Web-APIs, gehostete Services',
        },
    ],
    'commands': [
        {'cmd': 'claude mcp add <name> -- <command>', 'desc': 'stdio-Server hinzufügen'},
        {'cmd': 'claude mcp add <name> --url <url>', 'desc': 'SSE-Server hinzufügen'},
        {'cmd': 'claude mcp add <name> --scope user', 'desc': 'Global für alle Projekte hinzufügen'},
        {'cmd': 'claude mcp list', 'desc': 'Alle konfigurierten Server anzeigen'},
        {'cmd': 'claude mcp get <name>', 'desc': 'Details eines Servers anzeigen'},
        {'cmd': 'claude mcp remove <name>', 'desc': 'Server entfernen'},
        {'cmd': '/mcp', 'desc': 'Status aller Server in der aktuellen Session anzeigen'},
    ],
    'popular_servers': [
        {
            'name': 'filesystem',
            'package': '@modelcontextprotocol/server-filesystem',
            'description': 'Zugriff auf das lokale Dateisystem mit konfigurierbaren Pfaden',
            'install': 'claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem /allowed/path',
            'category': 'Filesystem',
        },
        {
            'name': 'github',
            'package': '@modelcontextprotocol/server-github',
            'description': 'GitHub API: Repos, Issues, PRs, Commits lesen und schreiben',
            'install': 'GITHUB_TOKEN=ghp_xxx claude mcp add github -- npx -y @modelcontextprotocol/server-github',
            'category': 'Git & Code',
        },
        {
            'name': 'gitlab',
            'package': '@modelcontextprotocol/server-gitlab',
            'description': 'GitLab API Integration für Issues, MRs und Repositories',
            'install': 'GITLAB_TOKEN=xxx claude mcp add gitlab -- npx -y @modelcontextprotocol/server-gitlab',
            'category': 'Git & Code',
        },
        {
            'name': 'postgres',
            'package': '@modelcontextprotocol/server-postgres',
            'description': 'PostgreSQL-Datenbankzugriff: Schema lesen, Queries ausführen',
            'install': 'claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres postgresql://localhost/mydb',
            'category': 'Datenbanken',
        },
        {
            'name': 'sqlite',
            'package': '@modelcontextprotocol/server-sqlite',
            'description': 'SQLite-Datenbankzugriff und Abfragen',
            'install': 'claude mcp add sqlite -- npx -y @modelcontextprotocol/server-sqlite /path/to/db.sqlite',
            'category': 'Datenbanken',
        },
        {
            'name': 'brave-search',
            'package': '@modelcontextprotocol/server-brave-search',
            'description': 'Websuche via Brave Search API',
            'install': 'BRAVE_API_KEY=xxx claude mcp add brave-search -- npx -y @modelcontextprotocol/server-brave-search',
            'category': 'Web & APIs',
        },
        {
            'name': 'puppeteer',
            'package': '@modelcontextprotocol/server-puppeteer',
            'description': 'Browser-Automatisierung: Screenshots, Web-Scraping, Navigation',
            'install': 'claude mcp add puppeteer -- npx -y @modelcontextprotocol/server-puppeteer',
            'category': 'Web & APIs',
        },
        {
            'name': 'slack',
            'package': '@modelcontextprotocol/server-slack',
            'description': 'Slack: Nachrichten senden, Kanäle lesen, User-Info',
            'install': 'SLACK_BOT_TOKEN=xxx claude mcp add slack -- npx -y @modelcontextprotocol/server-slack',
            'category': 'Kommunikation',
        },
        {
            'name': 'memory',
            'package': '@modelcontextprotocol/server-memory',
            'description': 'Persistentes Knowledge Graph Memory über Sessions hinweg',
            'install': 'claude mcp add memory -- npx -y @modelcontextprotocol/server-memory',
            'category': 'Produktivität',
        },
        {
            'name': 'sequential-thinking',
            'package': '@modelcontextprotocol/server-sequential-thinking',
            'description': 'Strukturiertes schrittweises Denken für komplexe Probleme',
            'install': 'claude mcp add thinking -- npx -y @modelcontextprotocol/server-sequential-thinking',
            'category': 'Produktivität',
        },
    ],
    'config_example': '''{
  "mcpServers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/user/projects"],
      "env": {}
    },
    "my-api": {
      "type": "sse",
      "url": "http://localhost:8080/sse",
      "headers": {
        "Authorization": "Bearer TOKEN"
      }
    }
  }
}''',
}

SETTINGS_DATA = {
    'locations': [
        {'path': '~/.claude/settings.json', 'scope': 'Global (User)', 'desc': 'Gilt für alle Projekte und Sessions'},
        {'path': '.claude/settings.json', 'scope': 'Projekt (Shared)', 'desc': 'Gilt für das Projekt, kann im Repo committet werden'},
        {'path': '.claude/settings.local.json', 'scope': 'Projekt (Lokal)', 'desc': 'Projekt-spezifisch, nicht im Repo (in .gitignore)'},
    ],
    'priority': 'Projekt-local > Projekt-shared > Global',
    'key_list': [
        {
            'key': 'model',
            'type': 'string',
            'default': 'claude-sonnet-4-6',
            'description': 'Standard-Modell für alle Sessions',
            'example': '"model": "claude-opus-4-7"',
            'category': 'Modell',
        },
        {
            'key': 'permissions.allow',
            'type': 'array',
            'default': '[]',
            'description': 'Liste erlaubter Tool-Patterns (keine Bestätigung nötig)',
            'example': '"allow": ["Bash(git *)", "Read", "Edit"]',
            'category': 'Berechtigungen',
        },
        {
            'key': 'permissions.deny',
            'type': 'array',
            'default': '[]',
            'description': 'Liste verbotener Tool-Patterns (immer blockiert)',
            'example': '"deny": ["Bash(rm -rf *)"]',
            'category': 'Berechtigungen',
        },
        {
            'key': 'hooks',
            'type': 'object',
            'default': '{}',
            'description': 'Hook-Konfiguration für automatische Aktionen bei Events',
            'example': 'Siehe Hooks-Seite',
            'category': 'Hooks',
        },
        {
            'key': 'mcpServers',
            'type': 'object',
            'default': '{}',
            'description': 'MCP-Server Konfiguration',
            'example': 'Siehe MCP-Seite',
            'category': 'MCP',
        },
        {
            'key': 'env',
            'type': 'object',
            'default': '{}',
            'description': 'Umgebungsvariablen die in jeder Session gesetzt werden',
            'example': '"env": {"NODE_ENV": "development", "DEBUG": "true"}',
            'category': 'Umgebung',
        },
        {
            'key': 'cleanupPeriodDays',
            'type': 'number',
            'default': '30',
            'description': 'Wie lange Konversationsverläufe aufbewahrt werden (in Tagen)',
            'example': '"cleanupPeriodDays": 90',
            'category': 'Session',
        },
        {
            'key': 'includeCoAuthored',
            'type': 'boolean',
            'default': 'true',
            'description': 'Fügt "Co-Authored-By: Claude" zu Git-Commits hinzu',
            'example': '"includeCoAuthored": false',
            'category': 'Git',
        },
        {
            'key': 'preferredNotifChannel',
            'type': 'string',
            'default': 'auto',
            'description': 'Bevorzugter Notification-Kanal: auto, terminal, iterm2, desktop',
            'example': '"preferredNotifChannel": "iterm2"',
            'category': 'Notifications',
        },
        {
            'key': 'autoUpdates',
            'type': 'boolean',
            'default': 'true',
            'description': 'Automatische Updates aktivieren/deaktivieren',
            'example': '"autoUpdates": false',
            'category': 'Updates',
        },
    ],
    'permission_patterns': [
        {'pattern': 'Bash', 'desc': 'Alle Bash-Befehle erlauben'},
        {'pattern': 'Bash(git *)', 'desc': 'Nur git-Befehle erlauben'},
        {'pattern': 'Bash(npm run *)', 'desc': 'Nur npm run Befehle'},
        {'pattern': 'Read', 'desc': 'Alle Datei-Leseoperationen'},
        {'pattern': 'Edit', 'desc': 'Alle Datei-Editieroperationen'},
        {'pattern': 'Write', 'desc': 'Neue Dateien schreiben'},
        {'pattern': 'WebFetch', 'desc': 'URLs abrufen'},
        {'pattern': 'WebSearch', 'desc': 'Websuchen durchführen'},
        {'pattern': 'mcp__servername__*', 'desc': 'Alle Tools eines MCP-Servers'},
    ],
    'full_example': '''{
  "model": "claude-sonnet-4-6",
  "cleanupPeriodDays": 90,
  "includeCoAuthored": true,
  "env": {
    "NODE_ENV": "development"
  },
  "permissions": {
    "allow": [
      "Bash(git *)",
      "Bash(npm run *)",
      "Bash(pytest *)",
      "Read",
      "Edit",
      "Write"
    ],
    "deny": [
      "Bash(rm -rf *)"
    ]
  },
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e \\"display notification \\"$CLAUDE_NOTIFICATION\\" with title \\"Claude Code\\""
          }
        ]
      }
    ]
  },
  "mcpServers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
    }
  }
}''',
}

WORKFLOWS = [
    {
        'title': 'Feature Branch komplett entwickeln',
        'category': 'Git & Development',
        'difficulty': 'Mittel',
        'description': 'Von der Idee bis zum fertigen PR in einem Workflow',
        'steps': [
            'git checkout -b feature/my-feature',
            'claude "Implementiere Feature X. Schreibe Tests dazu."',
            'Überprüfe die Änderungen und teste manuell',
            'claude "Review deinen eigenen Code auf Bugs und Edge Cases"',
            'git add . && git commit',
            'claude "Schreibe eine PR-Beschreibung für diese Änderungen"',
        ],
        'tips': 'Nutze /review für einen finalen Code-Review bevor du pushst.',
        'code': None,
    },
    {
        'title': 'Codebase verstehen (onboarding)',
        'category': 'Exploration',
        'difficulty': 'Einfach',
        'description': 'Neues Projekt schnell verstehen mit Claude als Guide',
        'steps': [
            'cd neues-projekt/',
            'claude "Erkläre mir die Architektur dieses Projekts. Was sind die wichtigsten Dateien und wie interagieren sie?"',
            'claude "Was sind die häufigsten Muster in diesem Codebase?"',
            'claude "Welche Tests gibt es und wie führe ich sie aus?"',
            'claude "Was sind potenzielle Schwachstellen oder technische Schulden?"',
        ],
        'tips': 'Lass Claude zuerst /init ausführen um eine CLAUDE.md zu erstellen.',
        'code': None,
    },
    {
        'title': 'Bug systematisch debuggen',
        'category': 'Debugging',
        'difficulty': 'Mittel',
        'description': 'Strukturierter Bug-Hunt mit Claude',
        'steps': [
            'claude "Hier ist der Fehler: [Fehlermeldung]. Erkläre was ihn verursacht."',
            'claude "Zeige mir alle Stellen im Code die zu diesem Fehler führen könnten"',
            'claude "Schreibe einen reproduzierenden Test für diesen Bug"',
            'claude "Fixe den Bug und stelle sicher dass der Test grün wird"',
            'claude "Gibt es ähnliche Bugs an anderen Stellen?"',
        ],
        'tips': 'Paste den vollständigen Stack-Trace in den ersten Prompt.',
        'code': None,
    },
    {
        'title': 'Legacy-Code refactoren',
        'category': 'Refactoring',
        'difficulty': 'Schwer',
        'description': 'Sicheres Refactoring mit Tests als Sicherheitsnetz',
        'steps': [
            'claude "Analysiere [Datei] und erkläre was sie macht"',
            'claude "Schreibe Tests die das aktuelle Verhalten abdecken BEVOR wir refactoren"',
            'Überprüfe und committe die Tests',
            'claude "Refactore [Datei] mit diesen Zielen: [Ziele]. Die Tests müssen grün bleiben."',
            'claude "Gibt es weitere Verbesserungen ohne Verhaltensänderung?"',
        ],
        'tips': 'Committe die Tests separat vom Refactoring für eine saubere Git-History.',
        'code': None,
    },
    {
        'title': 'Tests schreiben für bestehenden Code',
        'category': 'Testing',
        'difficulty': 'Einfach',
        'description': 'Umfassende Test-Suite für ungetesteten Code erstellen',
        'steps': [
            'claude "Analysiere [Datei/Funktion] und liste alle zu testenden Cases auf"',
            'claude "Schreibe Unit-Tests für alle aufgelisteten Cases"',
            'claude "Schreibe Edge-Case-Tests: null-Werte, leere Listen, Grenzwerte"',
            'claude "Gibt es Integrations-Tests die ich schreiben sollte?"',
        ],
        'tips': 'Frage explizit nach Edge Cases — Claude testet standardmäßig den Happy Path.',
        'code': None,
    },
    {
        'title': 'Commit Messages und PR-Beschreibungen',
        'category': 'Git & Development',
        'difficulty': 'Einfach',
        'description': 'Professionelle Git-Nachrichten automatisch generieren',
        'steps': [],
        'tips': None,
        'code': '''# Commit Message aus git diff generieren
git diff --staged | claude -p "Schreibe eine präzise Commit-Message im Conventional-Commits-Format für diesen Diff"

# PR-Beschreibung generieren
git log main..HEAD --oneline | claude -p "Schreibe eine PR-Beschreibung mit Summary, Changes und Test-Plan"

# Interaktiv
claude "Ich habe folgende Änderungen gemacht: [git diff]. Schreibe einen Commit."''',
    },
    {
        'title': 'API-Dokumentation generieren',
        'category': 'Dokumentation',
        'difficulty': 'Einfach',
        'description': 'Automatische API-Docs aus Code generieren',
        'steps': [
            'claude "Analysiere alle API-Endpoints in [Datei]"',
            'claude "Schreibe OpenAPI/Swagger-Dokumentation für diese Endpoints"',
            'claude "Generiere Beispiel-Requests und -Responses für jeden Endpoint"',
        ],
        'tips': 'Gib Claude den Router-/Controller-Code, nicht nur die Models.',
        'code': None,
    },
    {
        'title': 'Shell-Scripting mit Claude',
        'category': 'Automatisierung',
        'difficulty': 'Mittel',
        'description': 'Claude in Shell-Pipelines und Automations-Skripten nutzen',
        'steps': [],
        'tips': 'Nutze --print (-p) für nicht-interaktive Nutzung in Skripten.',
        'code': '''#!/bin/bash
# Automatisches Code-Review für geänderte Dateien
CHANGED=$(git diff --name-only HEAD~1)
for file in $CHANGED; do
  echo "=== Review: $file ==="
  cat "$file" | claude -p "Review diesen Code auf Bugs und Sicherheitsprobleme. Kurz und präzise."
done

# Git Commit Message automatisch generieren
git add -A
MSG=$(git diff --staged | claude -p "Conventional Commit Message, nur die Message, kein Erklärungstext")
git commit -m "$MSG"''',
    },
    {
        'title': 'Datenbankmigrationen planen',
        'category': 'Datenbanken',
        'difficulty': 'Schwer',
        'description': 'Sichere Schema-Änderungen mit Claude planen und implementieren',
        'steps': [
            'claude "Hier ist mein aktuelles DB-Schema: [Schema]. Ich möchte [Änderung]. Was sind die Risiken?"',
            'claude "Schreibe eine Migration die backward-compatible ist"',
            'claude "Schreibe einen Rollback-Plan falls die Migration fehlschlägt"',
            'claude "Welche Indices sollte ich hinzufügen für die neuen Queries?"',
        ],
        'tips': 'Immer nach einem Rollback-Plan fragen!',
        'code': None,
    },
    {
        'title': 'Security Audit',
        'category': 'Security',
        'difficulty': 'Schwer',
        'description': 'Systematische Sicherheitsüberprüfung des Codes',
        'steps': [
            'claude "Führe einen Security Audit dieser Datei durch. Fokus auf OWASP Top 10."',
            'claude "Prüfe auf SQL-Injection-Risiken in den Datenbankzugriffen"',
            'claude "Sind Authentifizierung und Autorisierung korrekt implementiert?"',
            'claude "Prüfe auf hardcoded Secrets und unsichere Konfigurationen"',
            '/review (für Branch-weiten Review)',
        ],
        'tips': 'Nutze /security-review Skill für einen strukturierten Security-Bericht.',
        'code': None,
    },
]

PROMPT_TIPS = [
    {
        'category': 'Kontext geben',
        'title': 'Kontext zuerst, Aufgabe danach',
        'body': 'Gib zuerst relevanten Kontext, dann die eigentliche Aufgabe. Claude verarbeitet Kontext am Anfang des Prompts besser.',
        'bad': '"Fixe den Bug in der Auth-Middleware"',
        'good': '"Ich habe eine Express.js-App mit JWT-Auth. Die Middleware in auth.js:45 gibt 401 für valide Tokens zurück. Der Token wird korrekt signiert (ich habe es geprüft). Analysiere warum die Validierung fehlschlägt."',
    },
    {
        'category': 'Präzision',
        'title': 'Constraints explizit nennen',
        'body': 'Nenne was NICHT geändert werden soll, welche Patterns du beibehältst, und welche Tests grün bleiben müssen.',
        'bad': '"Refactore die UserService-Klasse"',
        'good': '"Refactore UserService.py. Behalte die öffentliche API, die Tests in test_user.py müssen grün bleiben. Ziel: Dependency Injection einführen. Verändere die Datenbank-Schicht nicht."',
    },
    {
        'category': 'Output-Format',
        'title': 'Gewünschtes Format spezifizieren',
        'body': 'Sage Claude explizit in welchem Format du die Antwort willst — Code, Liste, Tabelle, JSON, etc.',
        'bad': '"Was sind die Performance-Probleme?"',
        'good': '"Analysiere die Performance-Probleme in api.py und gib mir: 1) Eine priorisierte Liste der Probleme, 2) Für jedes Problem: Ursache und Fix als Code-Snippet, 3) Geschätzte Performance-Verbesserung"',
    },
    {
        'category': 'Iteratives Arbeiten',
        'title': 'Schrittweise vorgehen bei komplexen Tasks',
        'body': 'Teile große Aufgaben in Schritte auf. Lass Claude jeden Schritt bestätigen bevor der nächste beginnt.',
        'bad': '"Baue ein komplettes User-Management-System mit Auth, Rollen und Audit-Log"',
        'good': '"Schritt 1: Entwirf das Datenbankschema für User-Management. Zeige mir das Schema zur Bestätigung bevor du Code schreibst."',
    },
    {
        'category': 'Fehlerbehebung',
        'title': 'Vollständige Fehlermeldungen einfügen',
        'body': 'Immer den kompletten Stack-Trace, die Fehlermeldung UND den relevanten Code-Kontext mitgeben.',
        'bad': '"Es gibt einen TypeError"',
        'good': '"TypeError: Cannot read properties of undefined (reading \'id\')\n  at UserService.getUser (user.service.ts:42)\n  at AuthController.login (auth.controller.ts:28)\n\nCode: [Relevanter Ausschnitt]"',
    },
    {
        'category': 'Review-Qualität',
        'title': 'Spezifischen Review-Fokus setzen',
        'body': 'Sage Claude worauf es beim Review besonders achten soll. Allgemeine Review-Anfragen bekommen allgemeine Antworten.',
        'bad': '"Review meinen Code"',
        'good': '"Review diesen Code mit Fokus auf: 1) Race Conditions bei concurrent Requests, 2) Memory Leaks, 3) Error Handling für alle Fehlerpfade. Ignoriere Style-Fragen."',
    },
    {
        'category': 'Entscheidungen',
        'title': 'Trade-offs explizit anfragen',
        'body': 'Wenn du zwischen Optionen wählen musst, frag nach Trade-offs statt nach der "besten" Lösung.',
        'bad': '"Was ist die beste Datenbank für mein Projekt?"',
        'good': '"Vergleiche PostgreSQL vs MongoDB für mein Use-Case: Event-Sourcing, 10k Events/Sekunde, flexible Event-Schemas, ACID für Aggregates. Zeige Trade-offs in einer Tabelle."',
    },
    {
        'category': 'Produktivität',
        'title': 'CLAUDE.md für Projekt-Kontext nutzen',
        'body': 'Schreibe eine gute CLAUDE.md damit du nicht in jeder Session denselben Kontext wiederholen musst.',
        'bad': 'In jeder Session: "Ich nutze Python 3.12, das ist ein FastAPI-Projekt, wir nutzen ruff für Linting..."',
        'good': 'In CLAUDE.md: "## Tech Stack\n- Python 3.12, FastAPI, SQLAlchemy\n- ruff für Linting: `ruff check .`\n- Tests: `pytest -x`"',
    },
    {
        'category': 'Agentic Mode',
        'title': 'Autonomie explizit erlauben',
        'body': 'Wenn du möchtest dass Claude selbstständig handelt (Dateien lesen, Tests ausführen), sage es explizit.',
        'bad': '"Analysiere die Bugs" (Claude zögert bei Tool-Aufrufen)',
        'good': '"Analysiere die Bugs eigenständig: Lies relevante Dateien, führe Tests aus, recherchiere im Code. Frage nur wenn du wirklich nicht weiterkommst."',
    },
    {
        'category': 'Qualitätskontrolle',
        'title': 'Verifizierung anfordern',
        'body': 'Bitte Claude explizit seinen Code zu testen bevor er ihn präsentiert.',
        'bad': '"Schreibe eine Funktion die Palindrome erkennt"',
        'good': '"Schreibe eine Funktion die Palindrome erkennt. Teste sie mit: \'racecar\' (true), \'hello\' (false), \'\' (true), \'A man a plan a canal Panama\' (true, case-insensitive). Zeige die Test-Ausgabe."',
    },
]

CLAUDE_MD_EXAMPLES = [
    {
        'title': 'Flask-Webprojekt CLAUDE.md',
        'description': 'Beispiel für ein Flask-Webprojekt mit Datenbank',
        'content': '''# Projektname

## Projektübersicht
Flask-Webanwendung für [Zweck]. Nutzt PostgreSQL als Datenbank.

## Tech Stack
- Python 3.12, Flask 3.x, SQLAlchemy 2.x
- PostgreSQL (lokal via Docker)
- Bootstrap 5 + Jinja2-Templates
- pytest für Tests

## Häufige Befehle
```bash
# Entwicklungsserver starten
flask run --debug

# Tests ausführen
pytest -x -v

# Datenbank-Migration
flask db upgrade

# Linting
ruff check . && ruff format --check .
```

## Projektstruktur
```
app/
├── models/      # SQLAlchemy Models
├── routes/      # Flask Blueprints
├── templates/   # Jinja2-Templates
└── static/      # CSS, JS, Bilder
tests/           # pytest Tests
```

## Code-Konventionen
- Routen in Blueprints organisieren
- Models haben immer __repr__ und to_dict()
- Alle API-Endpunkte geben JSON zurück
- Fehler-Handling via @app.errorhandler

## Datenbank
- Lokale DB: postgresql://localhost/myapp_dev
- Migrations in migrations/ (Flask-Migrate)
- NIEMALS direkt in der Produktion testen
''',
    },
    {
        'title': 'TypeScript/Node.js Projekt',
        'description': 'Für ein TypeScript-Backend-Projekt',
        'content': '''# Backend API

## Stack
- Node.js 20, TypeScript 5.x, Express 4.x
- Prisma ORM, PostgreSQL
- Jest für Tests, ESLint + Prettier

## Befehle
```bash
npm run dev          # Dev mit hot-reload
npm run build        # TypeScript kompilieren
npm test             # Tests ausführen
npm run lint         # ESLint
npm run db:migrate   # Prisma migrate dev
npm run db:studio    # Prisma Studio öffnen
```

## Wichtige Konventionen
- Alle Handlers sind async/await, keine Callbacks
- Fehler-Handling: immer try/catch in Controllern
- Typen für alle Request/Response-Objekte definieren
- Validierung via zod-Schema vor jedem Handler

## Verbotenes
- KEINE any-Typen ohne Kommentar warum
- KEIN console.log in Production-Code (nutze logger)
- KEINE synchronen File-Operationen

## Environment
Nutze .env.local für lokale Entwicklung.
Produktions-Secrets NIE in Code committen.
''',
    },
    {
        'title': 'Minimales CLAUDE.md Template',
        'description': 'Kurzes aber effektives Template für schnelle Einrichtung',
        'content': '''# [Projektname]

## Aufgabe
[Ein Satz was dieses Projekt macht]

## Befehle
- Start: `[start-command]`
- Test: `[test-command]`
- Lint: `[lint-command]`

## Wichtige Dateien
- [file1]: [wofür]
- [file2]: [wofür]

## Konventionen
- [Wichtigste Konvention 1]
- [Wichtigste Konvention 2]
''',
    },
]

SDK_PATTERNS = [
    {
        'title': 'Einfacher Sub-Agent',
        'description': 'Einen Sub-Agent mit dem Agent SDK erstellen',
        'code': '''import anthropic

client = anthropic.Anthropic()

# Sub-Agent erstellen und starten
response = client.beta.messages.create(
    model="claude-opus-4-7",
    max_tokens=4096,
    tools=[{
        "type": "bash_20250124",
        "name": "bash"
    }],
    messages=[{
        "role": "user",
        "content": "Analysiere die Python-Dateien in . und gib mir eine Zusammenfassung"
    }],
    betas=["computer-use-2025-01-24"]
)

print(response.content)''',
    },
    {
        'title': 'Claude Code als Library',
        'description': 'Claude Code SDK in eigenem Python-Skript nutzen',
        'code': '''import subprocess
import json

def run_claude(prompt: str, cwd: str = ".") -> str:
    """Claude Code nicht-interaktiv aufrufen"""
    result = subprocess.run(
        ["claude", "-p", prompt, "--output-format", "json"],
        capture_output=True,
        text=True,
        cwd=cwd
    )
    if result.returncode == 0:
        data = json.loads(result.stdout)
        return data.get("result", "")
    raise RuntimeError(result.stderr)

# Beispiel: Code-Review automatisieren
review = run_claude("Review die Datei auth.py auf Sicherheitsprobleme")
print(review)''',
    },
    {
        'title': 'Parallele Sub-Agents',
        'description': 'Mehrere Agents parallel für verschiedene Aufgaben starten',
        'code': '''import subprocess
from concurrent.futures import ThreadPoolExecutor

def claude_task(args):
    task_name, prompt, directory = args
    result = subprocess.run(
        ["claude", "-p", prompt, "--dangerously-skip-permissions"],
        capture_output=True, text=True, cwd=directory
    )
    return task_name, result.stdout

tasks = [
    ("tests", "Führe alle Tests aus und berichte Ergebnisse", "/project"),
    ("lint", "Führe linting aus und liste alle Warnungen", "/project"),
    ("security", "Prüfe auf Sicherheitsprobleme in src/", "/project"),
]

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(claude_task, tasks))

for name, output in results:
    print(f"\\n=== {name.upper()} ===\\n{output}")''',
    },
]
