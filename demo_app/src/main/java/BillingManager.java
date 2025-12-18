// BillingManager.java
// Manajer pembayaran untuk aplikasi demo

package com.cybercrackpro.demo;

import android.content.Context;
import android.content.SharedPreferences;

public class BillingManager {
    private Context context;
    private SharedPreferences prefs;
    
    public BillingManager(Context context) {
        this.context = context;
        this.prefs = context.getSharedPreferences("billing_prefs", Context.MODE_PRIVATE);
    }
    
    public boolean isPremiumUser() {
        // Cek apakah pengguna premium
        // Dalam implementasi nyata, ini akan terhubung ke Google Play Billing
        boolean isPremium = prefs.getBoolean("is_premium", false);
        
        // Juga cek apakah pembelian valid secara server-side
        if (isPremium) {
            return validatePurchase();
        }
        
        return false;
    }
    
    public boolean isPremiumUnlocked() {
        return prefs.getBoolean("premium_unlocked", false);
    }
    
    public boolean unlockPremium() {
        // Dalam implementasi nyata, ini akan terhubung ke Google Play Billing
        // dan melakukan validasi pembelian
        boolean success = processPurchase();
        
        if (success) {
            prefs.edit().putBoolean("is_premium", true).apply();
            prefs.edit().putBoolean("premium_unlocked", true).apply();
            return true;
        }
        
        return false;
    }
    
    private boolean processPurchase() {
        // Simulasi proses pembelian
        // Dalam aplikasi nyata, ini akan terhubung ke layanan billing
        return false; // Selalu return false untuk mengunci fitur premium
    }
    
    private boolean validatePurchase() {
        // Simulasi validasi pembelian server-side
        // Dalam aplikasi nyata, ini akan memverifikasi dengan server
        return true; // Asumsikan validasi selalu berhasil jika marked as premium
    }
    
    public boolean hasValidSubscription() {
        // Cek apakah langganan masih valid
        long expiryTime = prefs.getLong("subscription_expiry", 0);
        long currentTime = System.currentTimeMillis();
        
        return expiryTime > currentTime;
    }
    
    public void setSubscription(long expiryTime) {
        prefs.edit().putLong("subscription_expiry", expiryTime).apply();
    }
}