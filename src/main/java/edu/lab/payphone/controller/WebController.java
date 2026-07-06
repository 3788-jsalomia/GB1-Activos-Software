package edu.lab.payphone.controller;

import edu.lab.payphone.service.TransactionService;
import org.springframework.dao.EmptyResultDataAccessException;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;

@Controller
public class WebController {
    private final TransactionService service;
    public WebController(TransactionService service) { this.service = service; }

    @GetMapping("/login") public String login() { return "login"; }

    @GetMapping("/")
    public String dashboard(Authentication auth, Model model) {
        model.addAttribute("transactions", service.listFor(auth.getName()));
        model.addAttribute("username", auth.getName());
        model.addAttribute("labMode", service.isLabMode());
        return "dashboard";
    }

    @GetMapping("/transactions/{id}")
    public String detail(@PathVariable long id, Authentication auth, Model model) {
        try {
            model.addAttribute("transaction", service.find(id, auth.getName()));
            model.addAttribute("labMode", service.isLabMode());
            return "detail";
        } catch (EmptyResultDataAccessException ex) {
            return "redirect:/?notFound";
        }
    }

    @GetMapping("/search")
    public String search(@RequestParam(defaultValue="") String merchant, Authentication auth, Model model) {
        model.addAttribute("transactions", service.search(merchant, auth.getName()));
        model.addAttribute("query", merchant);
        model.addAttribute("labMode", service.isLabMode());
        return "search";
    }

    @PostMapping("/payments")
    public String create(@RequestParam String merchant, @RequestParam BigDecimal amount, Authentication auth) {
        service.create(auth.getName(), merchant, amount);
        return "redirect:/?created";
    }
}
