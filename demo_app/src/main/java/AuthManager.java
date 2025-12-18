// AuthManager.java
// Manajer otentikasi untuk aplikasi demo

package com.cybercrackpro.demo;

import android.content.Context;
import android.content.SharedPreferences;

public class AuthManager {
    private Context context;
    private SharedPreferences prefs;
    
    public AuthManager(Context context) {
        this.context = context;
        this.prefs = context.getSharedPreferences("auth_prefs", Context.MODE_PRIVATE);
    }
    
    public boolean verifyLogin(String username, String password) {
        // Validasi login sederhana
        // Dalam implementasi nyata, ini akan terhubung ke server
        if (username == null || password == null) {
            return false;
        }
        
        // Simulasi verifikasi server
        boolean isValid = performServerVerification(username, password);
        
        if (isValid) {
            // Simpan status login
            prefs.edit().putBoolean("logged_in", true).apply();
            prefs.edit().putString("username", username).apply();
            return true;
        }
        
        return false;
    }
    
    private boolean performServerVerification(String username, String password) {
        // Simulasi panggilan API verifikasi
        // Dalam aplikasi nyata, ini akan terhubung ke server autentikasi
        return "demo".equals(username) && "password123".equals(password);
    }
    
    public boolean isLoggedIn() {
        return prefs.getBoolean("logged_in", false);
    }
    
    public void logout() {
        prefs.edit().putBoolean("logged_in", false).apply();
        prefs.edit().remove("username").apply();
    }
    
    public String getUsername() {
        return prefs.getString("username", null);
    }
}