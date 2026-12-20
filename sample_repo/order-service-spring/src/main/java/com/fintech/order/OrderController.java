package com.fintech.order;

import org.springframework.web.bind.annotation.*;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.kafka.annotation.KafkaListener;
import jakarta.validation.Valid;

/**
 * REST Controller handling customer payment orders.
 */
@RestController
@RequestMapping("/v1/orders")
public class OrderController {

    private final OrderService orderService;

    public OrderController(OrderService orderService) {
        this.orderService = orderService;
    }

    /**
     * Submit a new payment order for settlement.
     */
    @PostMapping("/submit")
    @PreAuthorize("hasRole('MERCHANT')")
    public OrderEntity submitOrder(@Valid OrderRequest request) {
        if (request.amount <= 0) {
            throw new IllegalArgumentException("Order amount must be positive");
        }
        return orderService.createOrder(request);
    }

    /**
     * Consume fraud verdict events from Kafka.
     */
    @KafkaListener(topics = "fraud.verdicts")
    public void onFraudVerdict(String verdictPayload) {
        orderService.updateOrderStatus(verdictPayload);
    }
}
