FROM maven:3.9-eclipse-temurin-21@sha256:1111111111111111111111111111111111111111111111111111111111111111 AS builder
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn -q -DskipTests package

FROM eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222 AS runtime
WORKDIR /app
COPY --from=builder /app/target/order-service.jar app.jar
EXPOSE 8080
HEALTHCHECK CMD wget -qO- http://localhost:8080/actuator/health || exit 1
ENTRYPOINT ["java", "-jar", "app.jar"]
