FROM node:24-alpine

WORKDIR /app
COPY package.json ./
RUN corepack enable && corepack prepare pnpm@latest --activate && pnpm install --ignore-scripts
COPY . .
RUN pnpm build

EXPOSE 3000
CMD ["pnpm", "start"]
