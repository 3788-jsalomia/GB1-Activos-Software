package edu.lab.payphone.model;

import java.math.BigDecimal;
import java.sql.Timestamp;

public class Transaction {
    private long id;
    private String owner;
    private String merchant;
    private BigDecimal amount;
    private String status;
    private Timestamp createdAt;

    public Transaction(long id, String owner, String merchant, BigDecimal amount, String status, Timestamp createdAt) {
        this.id = id; this.owner = owner; this.merchant = merchant; this.amount = amount;
        this.status = status; this.createdAt = createdAt;
    }
    public long getId() { return id; }
    public String getOwner() { return owner; }
    public String getMerchant() { return merchant; }
    public BigDecimal getAmount() { return amount; }
    public String getStatus() { return status; }
    public Timestamp getCreatedAt() { return createdAt; }
}
