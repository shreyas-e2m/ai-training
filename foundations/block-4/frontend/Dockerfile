FROM nginx:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html styles.css app.js /usr/share/nginx/html/
COPY 40-env.sh /docker-entrypoint.d/40-env.sh

RUN sed -i 's/\r$//' /docker-entrypoint.d/40-env.sh && chmod +x /docker-entrypoint.d/40-env.sh

EXPOSE 80
