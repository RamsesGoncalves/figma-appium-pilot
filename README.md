# Figma → Appium Pilot

Protótipo de portfólio em engenharia de IA e QA mobile. A pergunta do piloto é: **dá para sugerir seletores para testes Appium a partir de um design sem inventar elementos da tela?**

**Status:** comparação reproduzível com dados sintéticos. O projeto ainda não se conecta ao Figma, não captura a interface via Appium automaticamente e não usa um modelo de IA. O aplicativo de login Android e o teste Appium estão no repositório como código; o teste em emulador ainda não foi validado.

## Como funciona

```text
Design simulado + árvore de interface simulada
            ↓
Comparação exata de IDs/rótulos ou sobreposição de palavras
            ↓
Sugestão com evidência para revisão humana, ou abstenção
```

O comparador só sugere candidatos presentes na árvore fornecida. Quando há ambiguidade ou evidência insuficiente, pode se abster. A sugestão não executa ações nem decide se um teste passou.

## Rode a demonstração

Requisitos: Git e Python 3.10+. Não é preciso Android Studio, Figma, chave de API ou instalar bibliotecas Python para esta etapa.

```sh
git clone https://github.com/RamsesGoncalves/figma-appium-pilot.git
cd figma-appium-pilot

python3 -m unittest discover -s tests -v
python3 scripts/run_matcher.py --method exact --out reports/exact-local.json
python3 scripts/run_matcher.py --method token-overlap-proxy --out reports/token-local.json
python3 scripts/hash_fixtures.py
```

Na árvore sintética de referência, a comparação exata emitiu **6 sugestões e 1 abstenção**; a heurística por palavras, **1 sugestão e 6 abstenções**. São contagens sobre 7 elementos, **não** medidas de acurácia. A suíte tem **8 testes de fixture**, incluindo ambiguidade, elemento ausente e restrição a candidatos fornecidos.

## Android e Appium

O código em `app/` define um login sintético. O roteiro em `appium-tests/` define três resultados esperados: credenciais válidas abrem a tela Home; credenciais inválidas exibem erro; campo vazio exibe validação sem sair do login.

O roteiro é separado da demonstração Python. Para executá-lo, você precisa de um APK compilado do app, emulador Android, servidor Appium com UiAutomator2 e dependências Node do diretório `appium-tests/`. A automação ainda não foi verificada no emulador; os seletores dos campos vazios também precisam ser conferidos na hierarquia real. Não há resultado de E2E ou de ganho de produtividade publicado.

## Onde está cada parte

| Caminho | Conteúdo |
| --- | --- |
| `fixtures/` | Exemplos sintéticos, incluindo elementos renomeados, ausentes e ambíguos |
| `matcher/` e `scripts/` | Comparação, relatórios locais e hashes dos exemplos |
| `tests/` | Testes automatizados da comparação e da origem sintética dos dados |
| `app/` e `appium-tests/` | App sintético e roteiro de login para Appium |
