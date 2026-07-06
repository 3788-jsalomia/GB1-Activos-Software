package edu.lab.payphone.service;

import edu.lab.payphone.model.Transaction;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;

import java.math.BigDecimal;
import java.util.List;

@Service
public class TransactionService {
    private final JdbcTemplate jdbc;
    @Value("${lab.mode:false}") private boolean labMode;

    public TransactionService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    private final org.springframework.jdbc.core.RowMapper<Transaction> mapper = (rs, row) ->
            new Transaction(rs.getLong("id"), rs.getString("owner"), rs.getString("merchant"),
                    rs.getBigDecimal("amount"), rs.getString("status"), rs.getTimestamp("created_at"));

    public List<Transaction> listFor(String username) {
        return jdbc.query("SELECT * FROM transactions WHERE owner=? ORDER BY created_at DESC", mapper, username);
    }

    public Transaction find(long id, String username) {
        if (labMode) {
            // IDOR intencional: omite verificar propietario en el modo de práctica.
            return jdbc.queryForObject("SELECT * FROM transactions WHERE id=?", mapper, id);
        }
        return jdbc.queryForObject("SELECT * FROM transactions WHERE id=? AND owner=?", mapper, id, username);
    }

    public List<Transaction> search(String merchant, String username) {
        return jdbc.query("SELECT * FROM transactions WHERE owner=? AND LOWER(merchant) LIKE LOWER(?) ORDER BY id",
                mapper, username, "%" + merchant + "%");
    }

    public void create(String username, String merchant, BigDecimal amount) {
        if (merchant == null || merchant.trim().length() < 3 || amount == null || amount.signum() <= 0
                || amount.compareTo(new BigDecimal("5000")) > 0) {
            throw new IllegalArgumentException("Comercio o monto fuera de los límites permitidos");
        }
        jdbc.update("INSERT INTO transactions(owner,merchant,amount,status,created_at) VALUES(?,?,?,'APROBADA',CURRENT_TIMESTAMP)",
                username, merchant.trim(), amount);
        jdbc.update("INSERT INTO audit_log(actor,action,detail,created_at) VALUES(?,?,?,CURRENT_TIMESTAMP)",
                username, "PAYMENT_CREATED", "Pago simulado a " + merchant.trim());
    }

    public boolean isLabMode() { return labMode; }
}
