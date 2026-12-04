#!/usr/bin/env python3
"""Generate docs/lang/README.<code>.md from one template so every language says the same thing."""
import os

BAR = ("[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · "
       "[🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · "
       "[🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · "
       "[🇰🇷 한국어](README.ko.md)")

T = {
"fr": dict(title="Dockerfile multi-stage sécurisé pour Node.js",
 tag="**Essayez d'abord, installez ensuite.** Un clic, rien à installer : GitHub construit trois images et affiche les vrais chiffres.",
 s1="1. Tester (30 secondes, sans installation)",
 steps=["Ouvrez l'onglet **Actions** de ce dépôt.", "Choisissez **launchtest** dans la liste de gauche.", "Cliquez sur **Run workflow**, ouvrez l'exécution terminée et lisez le **Summary**."],
 cmt="Vous pouvez aussi commenter `/launchtest` sur une issue (propriétaire, membres et collaborateurs uniquement).",
 res="Résultat (exécution réelle du 4 déc. 2026)",
 h=["Image","Taille","Tourne en tant que","npm dedans"], r1="Mono-étage classique, `node:26`", r2="Mono-étage, `node:26-alpine`", r3="**Ce dépôt**",
 root="root (UID 0)", unpriv="utilisateur non privilégié (UID 1001)", yes="oui", no="non",
 b1="**Poids :** 366 Mo économisés (85 %) par rapport à l'image classique. Face à l'Alpine mono-étage, le gain n'est que d'environ 1 Mo : c'est Alpine qui allège l'image, pas le multi-stage.",
 b2="**Sécurité :** le processus n'est pas root, le gestionnaire de paquets est supprimé, les scripts d'installation sont désactivés et `tini` gère les signaux.",
 b3="Chaque exécution mesure à nouveau ; vos chiffres peuvent différer légèrement.",
 s2="2. Installer et utiliser", need="Docker est nécessaire.",
 app="L'application d'exemple répond sur `http://localhost:3000/health`. Pour votre propre application, remplacez `src/server.js` et le script `build` de `package.json`.",
 s3="3. Contenu", st=[("deps","Installe uniquement les dépendances de production, scripts désactivés"),("build","Installe les dépendances de développement et construit dans `dist/`"),("runtime","Copie le résultat, retire npm et yarn, tourne sous l'utilisateur `nodejs`")],
 hs=["Étape","Rôle"],
 s4="4. Limites", l=["L'application d'exemple est volontairement minuscule ; une vraie application pèse plus.","Cela réduit le risque mais ne garantit pas la sécurité : analysez votre image finale et mettez à jour les images de base.","Failles de sécurité : voir [SECURITY.md](../../SECURITY.md)."],
 lic="Licence", lictext="[PolyForm Strict 1.0.0](../../LICENSE) : gratuit pour un usage personnel et non commercial. **Il est interdit de le distribuer ou d'en faire des modifications ou œuvres dérivées.** Un usage commercial nécessite une licence séparée de l'auteur : ouvrez une issue.",
 note="Remarque : GitHub permet à chacun de forker un dépôt public selon ses conditions d'utilisation ; la licence s'applique toujours à l'usage du fork.",
 gh="Version anglaise : seule la [version anglaise](../../README.md) fait foi."),
"es": dict(title="Dockerfile multi-stage seguro para Node.js",
 tag="**Pruébalo primero, instálalo después.** Un clic, nada que instalar: GitHub construye tres imágenes y muestra los números reales.",
 s1="1. Probar (30 segundos, sin instalar)",
 steps=["Abre la pestaña **Actions** de este repositorio.", "Elige **launchtest** en la lista de la izquierda.", "Pulsa **Run workflow**, abre la ejecución terminada y lee el **Summary**."],
 cmt="También puedes comentar `/launchtest` en una issue (solo propietario, miembros y colaboradores).",
 res="Resultado (ejecución real del 4 dic. 2026)",
 h=["Imagen","Tamaño","Se ejecuta como","npm dentro"], r1="Una sola etapa clásica, `node:26`", r2="Una sola etapa, `node:26-alpine`", r3="**Este repositorio**",
 root="root (UID 0)", unpriv="usuario sin privilegios (UID 1001)", yes="sí", no="no",
 b1="**Peso:** 366 MB ahorrados (85 %) frente a la imagen clásica. Frente a Alpine de una etapa la ganancia es solo de ~1 MB: Alpine es lo que reduce la imagen, no el multi-stage.",
 b2="**Seguridad:** el proceso no es root, se elimina el gestor de paquetes, los scripts de instalación están desactivados y `tini` gestiona las señales.",
 b3="Cada ejecución mide de nuevo; tus cifras pueden variar ligeramente.",
 s2="2. Instalar y usar", need="Necesitas Docker.",
 app="La app de ejemplo responde en `http://localhost:3000/health`. Para tu propia app, sustituye `src/server.js` y el script `build` de `package.json`.",
 s3="3. Contenido", st=[("deps","Instala solo dependencias de producción, con scripts desactivados"),("build","Instala dependencias de desarrollo y compila en `dist/`"),("runtime","Copia el resultado, elimina npm y yarn, se ejecuta como el usuario `nodejs`")],
 hs=["Etapa","Función"],
 s4="4. Límites", l=["La app de ejemplo es minúscula a propósito; una app real pesa más.","Reduce el riesgo pero no garantiza la seguridad: analiza tu imagen final y mantén actualizadas las imágenes base.","Problemas de seguridad: consulta [SECURITY.md](../../SECURITY.md)."],
 lic="Licencia", lictext="[PolyForm Strict 1.0.0](../../LICENSE): gratis para uso personal y no comercial. **No puedes distribuirlo ni hacer cambios u obras derivadas.** El uso comercial requiere una licencia aparte del autor: abre una issue.",
 note="Nota: GitHub permite a cualquiera hacer fork de un repositorio público según sus términos; la licencia sigue aplicándose al uso del fork.",
 gh="Solo la [versión en inglés](../../README.md) es la de referencia."),
"pt": dict(title="Dockerfile multi-stage seguro para Node.js",
 tag="**Teste primeiro, instale depois.** Um clique, nada para instalar: o GitHub constrói três imagens e mostra os números reais.",
 s1="1. Testar (30 segundos, sem instalar)",
 steps=["Abra a aba **Actions** deste repositório.", "Escolha **launchtest** na lista à esquerda.", "Clique em **Run workflow**, abra a execução concluída e leia o **Summary**."],
 cmt="Você também pode comentar `/launchtest` em uma issue (apenas proprietário, membros e colaboradores).",
 res="Resultado (execução real de 4 dez. 2026)",
 h=["Imagem","Tamanho","Executa como","npm dentro"], r1="Estágio único clássico, `node:26`", r2="Estágio único, `node:26-alpine`", r3="**Este repositório**",
 root="root (UID 0)", unpriv="usuário sem privilégios (UID 1001)", yes="sim", no="não",
 b1="**Peso:** 366 MB economizados (85%) em relação à imagem clássica. Contra o Alpine de estágio único o ganho é de apenas ~1 MB: é o Alpine que reduz a imagem, não o multi-stage.",
 b2="**Segurança:** o processo não é root, o gerenciador de pacotes é removido, os scripts de instalação ficam desativados e o `tini` trata os sinais.",
 b3="Cada execução mede novamente; seus números podem variar um pouco.",
 s2="2. Instalar e usar", need="Você precisa do Docker.",
 app="O app de exemplo responde em `http://localhost:3000/health`. Para o seu app, substitua `src/server.js` e o script `build` do `package.json`.",
 s3="3. Conteúdo", st=[("deps","Instala só as dependências de produção, com scripts desativados"),("build","Instala dependências de desenvolvimento e compila em `dist/`"),("runtime","Copia o resultado, remove npm e yarn, executa como o usuário `nodejs`")],
 hs=["Estágio","Função"],
 s4="4. Limites", l=["O app de exemplo é minúsculo de propósito; um app real pesa mais.","Isso reduz o risco, mas não garante segurança: analise sua imagem final e mantenha as imagens base atualizadas.","Problemas de segurança: veja [SECURITY.md](../../SECURITY.md)."],
 lic="Licença", lictext="[PolyForm Strict 1.0.0](../../LICENSE): gratuito para uso pessoal e não comercial. **É proibido distribuir ou fazer alterações ou obras derivadas.** Uso comercial exige licença separada do autor: abra uma issue.",
 note="Nota: o GitHub permite que qualquer pessoa faça fork de um repositório público conforme seus termos; a licença continua valendo para o uso do fork.",
 gh="Apenas a [versão em inglês](../../README.md) é a de referência."),
"de": dict(title="Sicheres Multi-Stage-Dockerfile für Node.js",
 tag="**Erst testen, dann installieren.** Ein Klick, nichts zu installieren: GitHub baut drei Images und zeigt die echten Zahlen.",
 s1="1. Testen (30 Sekunden, ohne Installation)",
 steps=["Öffne den Tab **Actions** dieses Repositorys.", "Wähle links **launchtest**.", "Klicke **Run workflow**, öffne den fertigen Lauf und lies die **Summary**."],
 cmt="Du kannst auch `/launchtest` in einem Issue kommentieren (nur Eigentümer, Mitglieder und Mitwirkende).",
 res="Ergebnis (echter Lauf vom 4. Dez. 2026)",
 h=["Image","Größe","Läuft als","npm enthalten"], r1="Klassisch einstufig, `node:26`", r2="Einstufig, `node:26-alpine`", r3="**Dieses Repository**",
 root="root (UID 0)", unpriv="unprivilegierter Benutzer (UID 1001)", yes="ja", no="nein",
 b1="**Gewicht:** 366 MB gespart (85 %) gegenüber dem klassischen Image. Gegenüber einstufigem Alpine beträgt der Gewinn nur ca. 1 MB: Alpine macht das Image klein, nicht Multi-Stage.",
 b2="**Sicherheit:** Der Prozess läuft nicht als root, der Paketmanager ist entfernt, Installationsskripte sind deaktiviert und `tini` verarbeitet Signale.",
 b3="Jeder Lauf misst neu; deine Zahlen können leicht abweichen.",
 s2="2. Installieren und nutzen", need="Du brauchst Docker.",
 app="Die Beispiel-App antwortet unter `http://localhost:3000/health`. Für deine eigene App ersetze `src/server.js` und das `build`-Skript in `package.json`.",
 s3="3. Inhalt", st=[("deps","Installiert nur Produktions-Abhängigkeiten, Skripte deaktiviert"),("build","Installiert Entwicklungs-Abhängigkeiten und baut nach `dist/`"),("runtime","Kopiert das Ergebnis, entfernt npm und yarn, läuft als Benutzer `nodejs`")],
 hs=["Stufe","Aufgabe"],
 s4="4. Grenzen", l=["Die Beispiel-App ist absichtlich winzig; echte Apps sind größer.","Das senkt das Risiko, garantiert aber keine Sicherheit: Scanne dein finales Image und halte Basis-Images aktuell.","Sicherheitslücken: siehe [SECURITY.md](../../SECURITY.md)."],
 lic="Lizenz", lictext="[PolyForm Strict 1.0.0](../../LICENSE): kostenlos für private und nicht kommerzielle Nutzung. **Weitergabe sowie Änderungen oder abgeleitete Werke sind nicht erlaubt.** Kommerzielle Nutzung erfordert eine separate Lizenz des Autors: Eröffne ein Issue.",
 note="Hinweis: GitHub erlaubt jedem, ein öffentliches Repository gemäß seinen Nutzungsbedingungen zu forken; die Lizenz gilt weiterhin für die Nutzung des Forks.",
 gh="Maßgeblich ist nur die [englische Version](../../README.md)."),
"zh": dict(title="面向 Node.js 的安全多阶段 Dockerfile",
 tag="**先试用，再安装。** 只需点一下，无需安装任何东西：GitHub 会构建三个镜像并显示真实数据。",
 s1="1. 试用（30 秒，无需安装）",
 steps=["打开本仓库的 **Actions** 标签页。", "在左侧列表中选择 **launchtest**。", "点击 **Run workflow**，打开运行完成的记录并查看 **Summary**。"],
 cmt="你也可以在任意 issue 下评论 `/launchtest`（仅限仓库所有者、成员和协作者）。",
 res="结果（2026 年 12 月 4 日的真实运行）",
 h=["镜像","大小","运行身份","内含 npm"], r1="经典单阶段，`node:26`", r2="单阶段，`node:26-alpine`", r3="**本仓库**",
 root="root（UID 0）", unpriv="非特权用户（UID 1001）", yes="是", no="否",
 b1="**体积：** 相比经典镜像节省 366 MB（85%）。相比单阶段 Alpine 仅少约 1 MB：真正缩小镜像的是 Alpine，而不是多阶段构建。",
 b2="**安全：** 进程不以 root 运行，已移除包管理器，已禁用安装脚本，并由 `tini` 处理信号。",
 b3="每次运行都会重新测量；你的数字可能略有不同。",
 s2="2. 安装与使用", need="需要安装 Docker。",
 app="示例应用在 `http://localhost:3000/health` 响应。要用于你自己的应用，请替换 `src/server.js` 和 `package.json` 中的 `build` 脚本。",
 s3="3. 内容", st=[("deps","只安装生产依赖，禁用脚本"),("build","安装开发依赖并构建到 `dist/`"),("runtime","复制构建结果，移除 npm 和 yarn，以用户 `nodejs` 运行")],
 hs=["阶段","作用"],
 s4="4. 局限", l=["示例应用刻意做得很小；真实应用会更大。","这能降低风险，但不能保证安全：请扫描最终镜像并及时更新基础镜像。","安全问题：见 [SECURITY.md](../../SECURITY.md)。"],
 lic="许可证", lictext="[PolyForm Strict 1.0.0](../../LICENSE)：个人和非商业用途免费。**禁止分发，禁止修改或创作衍生作品。** 商业使用需向作者单独获取许可：请提交 issue。",
 note="注意：GitHub 的服务条款允许任何人 fork 公开仓库；许可证仍适用于 fork 的使用方式。",
 gh="仅[英文版](../../README.md)具有权威性。"),
"ja": dict(title="Node.js 向けの安全なマルチステージ Dockerfile",
 tag="**まず試して、あとでインストール。** ワンクリック、インストール不要。GitHub が 3 つのイメージをビルドして実測値を表示します。",
 s1="1. 試す（30 秒、インストール不要）",
 steps=["このリポジトリの **Actions** タブを開きます。", "左の一覧から **launchtest** を選びます。", "**Run workflow** をクリックし、完了した実行を開いて **Summary** を読みます。"],
 cmt="issue に `/launchtest` とコメントしても実行できます（オーナー、メンバー、コラボレーターのみ）。",
 res="結果（2026 年 12 月 4 日の実際の実行）",
 h=["イメージ","サイズ","実行ユーザー","npm 同梱"], r1="従来の単一ステージ、`node:26`", r2="単一ステージ、`node:26-alpine`", r3="**このリポジトリ**",
 root="root（UID 0）", unpriv="非特権ユーザー（UID 1001）", yes="あり", no="なし",
 b1="**サイズ：** 従来のイメージと比べて 366 MB 削減（85%）。単一ステージの Alpine と比べた差は約 1 MB だけです。小さくしているのは Alpine であり、マルチステージではありません。",
 b2="**セキュリティ：** プロセスは root で動かず、パッケージマネージャーは削除、インストールスクリプトは無効、シグナルは `tini` が処理します。",
 b3="実行のたびに再計測します。数値は多少異なる場合があります。",
 s2="2. インストールと使い方", need="Docker が必要です。",
 app="サンプルアプリは `http://localhost:3000/health` で応答します。自分のアプリに使うには `src/server.js` と `package.json` の `build` スクリプトを置き換えてください。",
 s3="3. 内容", st=[("deps","本番依存関係のみをインストール（スクリプト無効）"),("build","開発依存関係をインストールして `dist/` にビルド"),("runtime","成果物をコピーし、npm と yarn を削除して、ユーザー `nodejs` で実行")],
 hs=["ステージ","役割"],
 s4="4. 制限", l=["サンプルアプリは意図的に極小です。実際のアプリはもっと大きくなります。","リスクを下げますが、安全を保証するものではありません。最終イメージをスキャンし、ベースイメージを最新に保ってください。","セキュリティ上の問題：[SECURITY.md](../../SECURITY.md) を参照。"],
 lic="ライセンス", lictext="[PolyForm Strict 1.0.0](../../LICENSE)：個人および非商用は無料。**再配布、変更、二次的著作物の作成は禁止です。** 商用利用には作者との別途ライセンスが必要です。issue でご連絡ください。",
 note="注：GitHub の利用規約により誰でも公開リポジトリをフォークできます。フォークの利用にもライセンスは適用されます。",
 gh="正本は[英語版](../../README.md)のみです。"),
"ru": dict(title="Безопасный многоэтапный Dockerfile для Node.js",
 tag="**Сначала проверьте, потом устанавливайте.** Один клик, ничего устанавливать не нужно: GitHub соберёт три образа и покажет реальные цифры.",
 s1="1. Проверка (30 секунд, без установки)",
 steps=["Откройте вкладку **Actions** этого репозитория.", "Выберите **launchtest** в списке слева.", "Нажмите **Run workflow**, откройте завершённый запуск и прочитайте **Summary**."],
 cmt="Можно также написать `/launchtest` в комментарии к issue (только владелец, участники и соавторы).",
 res="Результат (реальный запуск 4 дек. 2026)",
 h=["Образ","Размер","Запускается от","npm внутри"], r1="Классический одноэтапный, `node:26`", r2="Одноэтапный, `node:26-alpine`", r3="**Этот репозиторий**",
 root="root (UID 0)", unpriv="непривилегированного пользователя (UID 1001)", yes="да", no="нет",
 b1="**Размер:** экономия 366 МБ (85 %) по сравнению с классическим образом. По сравнению с одноэтапным Alpine выигрыш лишь около 1 МБ: образ уменьшает Alpine, а не multi-stage.",
 b2="**Безопасность:** процесс не работает от root, менеджер пакетов удалён, скрипты установки отключены, сигналы обрабатывает `tini`.",
 b3="Каждый запуск измеряет заново; ваши цифры могут немного отличаться.",
 s2="2. Установка и использование", need="Нужен Docker.",
 app="Пример приложения отвечает по адресу `http://localhost:3000/health`. Для своего приложения замените `src/server.js` и скрипт `build` в `package.json`.",
 s3="3. Состав", st=[("deps","Устанавливает только production-зависимости, скрипты отключены"),("build","Устанавливает dev-зависимости и собирает в `dist/`"),("runtime","Копирует результат, удаляет npm и yarn, работает от пользователя `nodejs`")],
 hs=["Этап","Роль"],
 s4="4. Ограничения", l=["Пример приложения намеренно крошечный; реальные приложения весят больше.","Это снижает риск, но не гарантирует безопасность: сканируйте итоговый образ и обновляйте базовые образы.","Уязвимости: см. [SECURITY.md](../../SECURITY.md)."],
 lic="Лицензия", lictext="[PolyForm Strict 1.0.0](../../LICENSE): бесплатно для личного и некоммерческого использования. **Распространять, изменять и создавать производные работы запрещено.** Для коммерческого использования нужна отдельная лицензия автора: создайте issue.",
 note="Примечание: условия GitHub позволяют любому делать форк публичного репозитория; лицензия по-прежнему действует на использование форка.",
 gh="Авторитетна только [английская версия](../../README.md)."),
"hi": dict(title="Node.js के लिए सुरक्षित मल्टी-स्टेज Dockerfile",
 tag="**पहले आज़माएँ, फिर इंस्टॉल करें।** एक क्लिक, कुछ इंस्टॉल नहीं करना: GitHub तीन इमेज बनाकर असली आँकड़े दिखाता है।",
 s1="1. आज़माएँ (30 सेकंड, बिना इंस्टॉल)",
 steps=["इस रिपॉज़िटरी का **Actions** टैब खोलें।", "बाईं सूची में **launchtest** चुनें।", "**Run workflow** दबाएँ, पूरा हुआ रन खोलें और **Summary** पढ़ें।"],
 cmt="आप किसी issue में `/launchtest` कमेंट भी कर सकते हैं (केवल मालिक, सदस्य और सहयोगी)।",
 res="परिणाम (4 दिसं. 2026 का असली रन)",
 h=["इमेज","आकार","किस यूज़र से चलता है","npm अंदर"], r1="क्लासिक सिंगल-स्टेज, `node:26`", r2="सिंगल-स्टेज, `node:26-alpine`", r3="**यह रिपॉज़िटरी**",
 root="root (UID 0)", unpriv="बिना विशेषाधिकार वाला यूज़र (UID 1001)", yes="हाँ", no="नहीं",
 b1="**आकार:** क्लासिक इमेज की तुलना में 366 MB की बचत (85%)। सिंगल-स्टेज Alpine की तुलना में फ़र्क़ सिर्फ़ लगभग 1 MB है: इमेज को छोटा Alpine करता है, मल्टी-स्टेज नहीं।",
 b2="**सुरक्षा:** प्रोसेस root से नहीं चलता, पैकेज मैनेजर हटा दिया गया है, इंस्टॉल स्क्रिप्ट बंद हैं और सिग्नल `tini` संभालता है।",
 b3="हर रन दोबारा मापता है; आपके आँकड़े थोड़े अलग हो सकते हैं।",
 s2="2. इंस्टॉल और उपयोग", need="Docker ज़रूरी है।",
 app="उदाहरण ऐप `http://localhost:3000/health` पर जवाब देता है। अपने ऐप के लिए `src/server.js` और `package.json` का `build` स्क्रिप्ट बदलें।",
 s3="3. अंदर क्या है", st=[("deps","सिर्फ़ प्रोडक्शन डिपेंडेंसी इंस्टॉल करता है, स्क्रिप्ट बंद"),("build","डेव डिपेंडेंसी इंस्टॉल करके `dist/` में बिल्ड करता है"),("runtime","नतीजा कॉपी करता है, npm और yarn हटाता है, यूज़र `nodejs` से चलता है")],
 hs=["स्टेज","काम"],
 s4="4. सीमाएँ", l=["उदाहरण ऐप जानबूझकर बहुत छोटा है; असली ऐप भारी होते हैं।","इससे जोखिम घटता है, सुरक्षा की गारंटी नहीं मिलती: अपनी अंतिम इमेज स्कैन करें और बेस इमेज अपडेट रखें।","सुरक्षा समस्याएँ: [SECURITY.md](../../SECURITY.md) देखें।"],
 lic="लाइसेंस", lictext="[PolyForm Strict 1.0.0](../../LICENSE): निजी और गैर-व्यावसायिक उपयोग के लिए मुफ़्त। **इसे वितरित करना, बदलना या इस पर आधारित रचनाएँ बनाना मना है।** व्यावसायिक उपयोग के लिए लेखक से अलग लाइसेंस चाहिए: issue खोलें।",
 note="नोट: GitHub की शर्तों के अनुसार कोई भी सार्वजनिक रिपॉज़िटरी फ़ोर्क कर सकता है; फ़ोर्क के उपयोग पर भी लाइसेंस लागू रहता है।",
 gh="केवल [अंग्रेज़ी संस्करण](../../README.md) ही प्रामाणिक है।"),
"ko": dict(title="Node.js용 안전한 멀티 스테이지 Dockerfile",
 tag="**먼저 써 보고, 나중에 설치하세요.** 클릭 한 번, 설치할 것 없음: GitHub가 이미지 세 개를 빌드해 실제 수치를 보여 줍니다.",
 s1="1. 테스트 (30초, 설치 불필요)",
 steps=["이 저장소의 **Actions** 탭을 엽니다.", "왼쪽 목록에서 **launchtest**를 선택합니다.", "**Run workflow**를 누르고, 끝난 실행을 열어 **Summary**를 확인합니다."],
 cmt="이슈에 `/launchtest`라고 댓글을 달아도 됩니다(소유자, 멤버, 협업자만 가능).",
 res="결과 (2026년 12월 4일 실제 실행)",
 h=["이미지","크기","실행 사용자","npm 포함"], r1="기존 단일 스테이지, `node:26`", r2="단일 스테이지, `node:26-alpine`", r3="**이 저장소**",
 root="root (UID 0)", unpriv="권한 없는 사용자 (UID 1001)", yes="있음", no="없음",
 b1="**용량:** 기존 이미지 대비 366MB 절감(85%). 단일 스테이지 Alpine과 비교하면 차이는 약 1MB뿐입니다. 이미지를 작게 만드는 것은 멀티 스테이지가 아니라 Alpine입니다.",
 b2="**보안:** 프로세스가 root로 실행되지 않고, 패키지 매니저를 제거했으며, 설치 스크립트를 끄고, 시그널은 `tini`가 처리합니다.",
 b3="실행할 때마다 다시 측정하므로 수치가 조금 다를 수 있습니다.",
 s2="2. 설치와 사용", need="Docker가 필요합니다.",
 app="예제 앱은 `http://localhost:3000/health`에서 응답합니다. 자신의 앱에 쓰려면 `src/server.js`와 `package.json`의 `build` 스크립트를 바꾸세요.",
 s3="3. 구성", st=[("deps","프로덕션 의존성만 설치, 스크립트 비활성화"),("build","개발 의존성을 설치하고 `dist/`로 빌드"),("runtime","결과물을 복사하고 npm과 yarn을 제거한 뒤 `nodejs` 사용자로 실행")],
 hs=["단계","역할"],
 s4="4. 한계", l=["예제 앱은 일부러 아주 작게 만들었습니다. 실제 앱은 더 큽니다.","위험을 줄여 줄 뿐 보안을 보장하지는 않습니다. 최종 이미지를 스캔하고 베이스 이미지를 최신으로 유지하세요.","보안 문제: [SECURITY.md](../../SECURITY.md)를 보세요."],
 lic="라이선스", lictext="[PolyForm Strict 1.0.0](../../LICENSE): 개인 및 비상업적 용도는 무료입니다. **배포, 수정, 2차 저작물 제작은 금지됩니다.** 상업적 사용은 저작자의 별도 라이선스가 필요합니다. 이슈를 열어 문의하세요.",
 note="참고: GitHub 약관상 누구나 공개 저장소를 포크할 수 있으며, 포크의 사용에도 라이선스가 적용됩니다.",
 gh="[영어 버전](../../README.md)만이 기준입니다."),
}

def render(c):
    st = "\n".join(f"| `{a}` | {b} |" for a, b in c["st"])
    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(c["steps"], 1))
    lim = "\n".join(f"- {x}" for x in c["l"])
    return f"""# {c['title']}

{c['tag']}

{BAR}

> {c['gh']}

## {c['s1']}

{steps}

{c['cmt']}

### {c['res']}

| {c['h'][0]} | {c['h'][1]} | {c['h'][2]} | {c['h'][3]} |
|---|---:|---:|:---:|
| {c['r1']} | 426 MB | {c['root']} | {c['yes']} |
| {c['r2']} | 61 MB | {c['root']} | {c['yes']} |
| {c['r3']} | **60 MB** | **{c['unpriv']}** | **{c['no']}** |

- {c['b1']}
- {c['b2']}
- {c['b3']}

## {c['s2']}

{c['need']}

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

{c['app']}

## {c['s3']}

| {c['hs'][0]} | {c['hs'][1]} |
|---|---|
{st}

## {c['s4']}

{lim}

## {c['lic']}

{c['lictext']}

{c['note']}
"""

os.makedirs("docs/lang", exist_ok=True)
for code, c in T.items():
    open(f"docs/lang/README.{code}.md", "w", encoding="utf-8").write(render(c))
print("generated", len(T), "files")
