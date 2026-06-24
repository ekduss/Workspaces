package org.example.tafiri.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

@Controller
public class MainController {

    @GetMapping("/")
    public String main() {
        return "Main_single";
    }

    @GetMapping("/{page}")
    public String test(@PathVariable("page") String pageName) {
        return pageName;
    }
}
