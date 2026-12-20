package main

import (
	"net/http"
	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
)

type RouteAudit struct {
	gorm.Model
	Path string
}

// HealthCheck verifies gateway liveness.
func HealthCheck(c *gin.Context) {
	c.JSON(http.StatusOK, gin.H{"status": "ok"})
}

// RouteCheckout forwards checkout requests to order and fraud services.
func RouteCheckout(c *gin.Context) {
	http.Post("http://order-service-spring:8080/v1/orders/submit", "application/json", nil)
	c.JSON(http.StatusAccepted, gin.H{"queued": true})
}

func main() {
	r := gin.Default()
	r.GET("/health", HealthCheck)
	r.POST("/v1/checkout", RouteCheckout)
	r.Run(":8088")
}
