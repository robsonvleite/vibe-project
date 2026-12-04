# Proposta · lembrete da daily no início da sessão

Só instalar com o ok do dono. O hook não roda a daily; só lembra o CTO.

Em `.claude/settings.json` da pasta onde o CTO trabalha:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "f=\"$CLAUDE_PROJECT_DIR/docs/decisoes-$(date +%Y-%m-%d).md\"; [ -f \"$f\" ] || echo 'Daily de hoje ainda não foi feita. Rode /vp-call antes do resto.'"
          }
        ]
      }
    ]
  }
}
```

O texto que o comando imprime entra como contexto da sessão. Se o arquivo de decisões de hoje já existe,
não aparece nada.
