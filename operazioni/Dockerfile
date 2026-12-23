# Build from the APIC archive root; image version/digest to be pinned by admin before production.
FROM nginx:stable-alpine
COPY operazioni/nginx.conf /etc/nginx/conf.d/default.conf
COPY site/dist/ /usr/share/nginx/html/
