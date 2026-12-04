# Baseline for launchtest: the common one-stage image. Not for production.
FROM node:26
WORKDIR /app
COPY . .
RUN npm install
CMD ["node", "src/server.js"]
