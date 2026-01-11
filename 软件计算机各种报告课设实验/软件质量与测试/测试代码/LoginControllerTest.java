package com.example.test3;


import java.net.URI;

import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.springframework.http.MediaType;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.http.HttpHeaders;
import org.springframework.test.context.junit4.SpringRunner;
import org.springframework.test.context.web.WebAppConfiguration;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.MvcResult;
import org.springframework.test.web.servlet.request.MockMvcRequestBuilders;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.context.WebApplicationContext;
import org.springframework.web.servlet.config.annotation.EnableWebMvc;

import com.example.test3.controller.LoginController;



//@EnableWebMvc
@AutoConfigureMockMvc
//@Transactional //测试后数据会回滚
//@WebAppConfiguration
@RunWith(SpringRunner.class)
@SpringBootTest
public class LoginControllerTest {

    @Autowired
    private MockMvc mvc;


    @Test
    public void test() throws Exception{

        //请求头
//        HttpHeaders headers = new HttpHeaders();
        //请求参数
        MultiValueMap<String, String> params = new LinkedMultiValueMap<String, String>();
        //请求URI，controller中接口上写明的mapping，不加配置的“server.servlet.context-path”
        String uri = "/Login/FindByAccount";

        //添加参数
        params.add("login_account", "0");
        params.add("login_password", "0");

        MvcResult result = mvc.perform(
                MockMvcRequestBuilders.get(uri)
                        .params(params)
                        .accept(MediaType.APPLICATION_JSON_UTF8)
        ).andReturn();


        int status = result.getResponse().getStatus(); //获取执行结果的状态
        String content= result.getResponse().getContentAsString(); //获取响应内容


        System.out.println("返回结果 "+ status + "  "+ content);

//        Assert.assertEquals("错误", 200,status);


    }



}
