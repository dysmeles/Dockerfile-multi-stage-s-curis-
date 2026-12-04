# Dockerfile multi-stage seguro para Node.js

**Teste primeiro, instale depois.** Um clique, nada para instalar: o GitHub constrói três imagens e mostra os números reais.

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> Apenas a [versão em inglês](../../README.md) é a de referência.

## 1. Testar (30 segundos, sem instalar)

1. Abra a aba **Actions** deste repositório.
2. Escolha **launchtest** na lista à esquerda.
3. Clique em **Run workflow**, abra a execução concluída e leia o **Summary**.

Você também pode comentar `/launchtest` em uma issue (apenas proprietário, membros e colaboradores).

### Resultado (execução real de 4 dez. 2026)

| Imagem | Tamanho | Executa como | npm dentro |
|---|---:|---:|:---:|
| Estágio único clássico, `node:26` | 426 MB | root (UID 0) | sim |
| Estágio único, `node:26-alpine` | 61 MB | root (UID 0) | sim |
| **Este repositório** | **60 MB** | **usuário sem privilégios (UID 1001)** | **não** |

- **Peso:** 366 MB economizados (85%) em relação à imagem clássica. Contra o Alpine de estágio único o ganho é de apenas ~1 MB: é o Alpine que reduz a imagem, não o multi-stage.
- **Segurança:** o processo não é root, o gerenciador de pacotes é removido, os scripts de instalação ficam desativados e o `tini` trata os sinais.
- Cada execução mede novamente; seus números podem variar um pouco.

## 2. Instalar e usar

Você precisa do Docker.

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

O app de exemplo responde em `http://localhost:3000/health`. Para o seu app, substitua `src/server.js` e o script `build` do `package.json`.

## 3. Conteúdo

| Estágio | Função |
|---|---|
| `deps` | Instala só as dependências de produção, com scripts desativados |
| `build` | Instala dependências de desenvolvimento e compila em `dist/` |
| `runtime` | Copia o resultado, remove npm e yarn, executa como o usuário `nodejs` |

## 4. Limites

- O app de exemplo é minúsculo de propósito; um app real pesa mais.
- Isso reduz o risco, mas não garante segurança: analise sua imagem final e mantenha as imagens base atualizadas.
- Problemas de segurança: veja [SECURITY.md](../../SECURITY.md).

## Licença

[PolyForm Strict 1.0.0](../../LICENSE): gratuito para uso pessoal e não comercial. **É proibido distribuir ou fazer alterações ou obras derivadas.** Uso comercial exige licença separada do autor: abra uma issue.

Nota: o GitHub permite que qualquer pessoa faça fork de um repositório público conforme seus termos; a licença continua valendo para o uso do fork.
