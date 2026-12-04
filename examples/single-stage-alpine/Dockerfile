# Baseline for launchtest: one stage on Alpine, still runs as root.
FROM node:26-alpine
WORKDIR /app
COPY . .
RUN npm install --omit=dev
CMD ["node", "src/server.js"]
