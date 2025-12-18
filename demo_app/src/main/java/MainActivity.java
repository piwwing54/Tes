// MainActivity.java
// Aplikasi Demo untuk Pengujian Injeksi Cyber Crack Pro

package com.cybercrackpro.demo;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends Activity {
    private TextView statusText;
    private Button loginButton;
    private Button premiumButton;
    private Button unlockFeaturesButton;
    
    private AuthManager authManager;
    private BillingManager billingManager;
    private SecurityManager securityManager;
    
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        
        // Inisialisasi manajer
        authManager = new AuthManager(this);
        billingManager = new BillingManager(this);
        securityManager = new SecurityManager(this);
        
        // Cek keamanan
        if (!securityManager.isDeviceSecure()) {
            Toast.makeText(this, "Device security check failed!", Toast.LENGTH_LONG).show();
            finish();
            return;
        }
        
        setContentView(R.layout.activity_main);
        
        statusText = findViewById(R.id.statusText);
        loginButton = findViewById(R.id.loginButton);
        premiumButton = findViewById(R.id.premiumButton);
        unlockFeaturesButton = findViewById(R.id.unlockFeaturesButton);
        
        updateUI();
        
        loginButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                handleLogin();
            }
        });
        
        premiumButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                handlePremiumCheck();
            }
        });
        
        unlockFeaturesButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                handleUnlockFeatures();
            }
        });
    }
    
    private void handleLogin() {
        // Simulasi login
        boolean isValid = authManager.verifyLogin("demo", "password123");
        if (isValid) {
            Toast.makeText(this, "Login successful!", Toast.LENGTH_SHORT).show();
            updateUI();
        } else {
            Toast.makeText(this, "Login failed!", Toast.LENGTH_SHORT).show();
        }
    }
    
    private void handlePremiumCheck() {
        // Cek status premium
        if (billingManager.isPremiumUser()) {
            Toast.makeText(this, "You are a premium user!", Toast.LENGTH_SHORT).show();
        } else {
            Toast.makeText(this, "Premium features locked!", Toast.LENGTH_SHORT).show();
        }
    }
    
    private void handleUnlockFeatures() {
        // Coba unlock fitur premium
        if (billingManager.isPremiumUnlocked()) {
            Toast.makeText(this, "Premium features already unlocked!", Toast.LENGTH_SHORT).show();
        } else if (billingManager.unlockPremium()) {
            Toast.makeText(this, "Premium features unlocked!", Toast.LENGTH_SHORT).show();
            updateUI();
        } else {
            Toast.makeText(this, "Cannot unlock premium features!", Toast.LENGTH_SHORT).show();
        }
    }
    
    private void updateUI() {
        String status = "Status: " + 
                       (authManager.isLoggedIn() ? "Logged In" : "Logged Out") + 
                       " | " + 
                       (billingManager.isPremiumUser() ? "Premium" : "Free");
        statusText.setText(status);
        
        unlockFeaturesButton.setEnabled(!billingManager.isPremiumUnlocked());
    }
}