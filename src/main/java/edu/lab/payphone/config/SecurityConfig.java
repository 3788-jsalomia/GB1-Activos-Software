package edu.lab.payphone.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.provisioning.InMemoryUserDetailsManager;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.web.SecurityFilterChain;

@Configuration
@EnableWebSecurity
public class SecurityConfig {
    @Value("${lab.mode:false}") private boolean labMode;

    @Bean
    public PasswordEncoder passwordEncoder() { return new BCryptPasswordEncoder(); }

    @Bean
    public InMemoryUserDetailsManager users(PasswordEncoder encoder) {
        UserDetails analyst = User.withUsername("analista")
                .password(encoder.encode(labMode ? "laboratorio" : "Cambiar-Esta-Clave-2026!"))
                .roles("USER").build();
        UserDetails auditor = User.withUsername("auditor")
                .password(encoder.encode(labMode ? "auditor" : "Cambiar-Auditor-2026!"))
                .roles("AUDITOR").build();
        return new InMemoryUserDetailsManager(analyst, auditor);
    }

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http.authorizeRequests()
                .antMatchers("/css/**", "/login", "/error").permitAll()
                .antMatchers("/audit/**").hasRole("AUDITOR")
                .anyRequest().authenticated()
            .and().formLogin().loginPage("/login").defaultSuccessUrl("/", true).permitAll()
            .and().logout().logoutSuccessUrl("/login?logout")
            .and().headers().frameOptions().deny();
        if (labMode) {
            http.csrf().disable(); // Vulnerabilidad intencional: solo perfil lab.
        } else {
            http.headers().contentSecurityPolicy("default-src 'self'; style-src 'self'");
        }
        return http.build();
    }
}
