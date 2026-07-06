package edu.lab.payphone;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.user;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest(properties = {"spring.datasource.url=jdbc:h2:mem:testdb", "spring.sql.init.mode=always"})
@AutoConfigureMockMvc
class PayphoneLabApplicationTests {
    @Autowired MockMvc mvc;

    @Test void anonymousIsRedirectedToLogin() throws Exception {
        mvc.perform(get("/")).andExpect(status().is3xxRedirection());
    }

    @Test void analystCannotReadAuditLog() throws Exception {
        mvc.perform(get("/audit").with(user("analista").roles("USER"))).andExpect(status().isForbidden());
    }

    @Test void ownerCannotReadAnotherUsersTransactionInSecureMode() throws Exception {
        mvc.perform(get("/transactions/2001").with(user("analista").roles("USER")))
                .andExpect(status().is3xxRedirection());
    }
}
