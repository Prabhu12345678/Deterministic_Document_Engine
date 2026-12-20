package com.fintech.order;

import org.springframework.stereotype.Service;
import jakarta.persistence.Entity;
import jakarta.persistence.Table;

@Entity
@Table(name = "orders")
class OrderEntity {
    public String orderId;
    public double amount;
}

@Service
public class OrderService {
    /**
     * Persist new order and publish order.created event.
     */
    public OrderEntity createOrder(OrderRequest req) {
        OrderEntity entity = new OrderEntity();
        entity.amount = req.amount;
        orderRepository.save(entity);
        kafkaTemplate.send("order.created", entity);
        return entity;
    }

    public void updateOrderStatus(String verdict) {
        if (verdict == null) {
            return;
        }
        orderRepository.updateStatus(verdict);
    }
}
