package edu.lab.payphone.controller;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class AuditController {
    private final JdbcTemplate jdbc;
    public AuditController(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @GetMapping("/audit")
    public String audit(Model model) {
        model.addAttribute("events", jdbc.queryForList("SELECT * FROM audit_log ORDER BY created_at DESC"));
        return "audit";
    }
}
