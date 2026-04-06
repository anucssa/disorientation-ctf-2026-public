FROM node:24.6.0
ENV NODE_ENV=production
WORKDIR /app

# Copy dependency manifests only
COPY package.json package-lock.json ./

# Install strictly from lockfile
RUN npm ci --only=production

# Copy application source
COPY . .

CMD ["node", "main.js"]