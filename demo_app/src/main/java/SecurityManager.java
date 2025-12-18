// SecurityManager.java
// Manajer keamanan untuk aplikasi demo

package com.cybercrackpro.demo;

import android.content.Context;
import android.content.pm.PackageManager;
import java.io.File;

public class SecurityManager {
    private Context context;
    
    public SecurityManager(Context context) {
        this.context = context;
    }
    
    public boolean isDeviceSecure() {
        // Cek berbagai indikator keamanan
        return !isRooted() && 
               !isEmulator() && 
               !hasDebuggingEnabled() && 
               isNotHooked();
    }
    
    private boolean isRooted() {
        // Cek file-file yang menunjukkan root
        String[] paths = {
            "/system/app/Superuser.apk",
            "/sbin/su",
            "/system/bin/su",
            "/system/xbin/su",
            "/data/local/xbin/su",
            "/data/local/bin/su",
            "/system/sd/xbin/su",
            "/system/bin/failsafe/su",
            "/data/local/su"
        };
        
        for (String path : paths) {
            if (new File(path).exists()) {
                return false; // Device rooted
            }
        }
        
        // Cek akses su
        Process process = null;
        try {
            process = Runtime.getRuntime().exec(new String[]{"su", "-c", "id"});
            if (process.waitFor() == 0) {
                return false; // Access to su successful
            }
        } catch (Exception e) {
            // Expected if device not rooted
        } finally {
            if (process != null) {
                process.destroy();
            }
        }
        
        return true; // Tidak rooted
    }
    
    private boolean isEmulator() {
        // Cek properti yang menunjukkan emulator
        String[] knownEmulatorProperties = {
            System.getProperty("ro.kernel.qemu"), // QEMU emulator
            System.getProperty("ro.hardware"), // Hardware property
            System.getProperty("ro.product.model"), // Model property
        };
        
        String[] emulatorIndicators = {
            "sdk", "emulator", "Android SDK built for x86", "generic"
        };
        
        for (String prop : knownEmulatorProperties) {
            if (prop != null) {
                for (String indicator : emulatorIndicators) {
                    if (prop.toLowerCase().contains(indicator.toLowerCase())) {
                        return true; // Emulator detected
                    }
                }
            }
        }
        
        return false; // Bukan emulator
    }
    
    private boolean hasDebuggingEnabled() {
        // Cek apakah debugging diaktifkan
        return (context.getApplicationInfo().flags & android.content.pm.ApplicationInfo.FLAG_DEBUGGABLE) != 0;
    }
    
    private boolean isNotHooked() {
        // Cek adanya framework hooking seperti Xposed
        // Cek beberapa kelas yang biasa digunakan oleh framework hooking
        try {
            Class<?> xposedClass = Class.forName("de.robv.android.xposed.XposedBridge");
            return false; // Xposed terdeteksi
        } catch (ClassNotFoundException e) {
            // Xposed tidak terdeteksi
        }
        
        try {
            Class<?> substrateClass = Class.forName("com.saurik.substrate.MS");
            return false; // Cydia Substrate terdeteksi
        } catch (ClassNotFoundException e) {
            // Substrate tidak terdeteksi
        }
        
        return true; // Tidak terdeteksi hooking
    }
    
    public boolean isSSLValid() {
        // Dalam implementasi nyata, ini akan memvalidasi SSL pinning
        return true;
    }
    
    public boolean isIntegrityValid() {
        // Cek integritas aplikasi
        // Dalam implementasi nyata, ini akan menggunakan Play Integrity API
        try {
            context.getPackageManager().getPackageInfo(context.getPackageName(), 
                PackageManager.GET_SIGNATURES);
            return true;
        } catch (Exception e) {
            return false;
        }
    }
}