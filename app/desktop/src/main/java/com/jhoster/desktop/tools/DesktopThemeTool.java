// Dosya Yolu: REPO_ROOT/app/desktop/src/main/java/com/jhoster/desktop/tools/DesktopThemeTool.java
// Amac: JavaFX sahnesine onayli gorunum paletini atamak
// Modul - Tool Java
// Version: 3.79.0
// Aciklama: Light default; -Djhoster.theme=light|dark|turkuaz
// Bagimli Oldugu Katman: View
package com.jhoster.desktop.tools;

import java.util.Locale;
import javafx.scene.Scene;

public final class DesktopThemeTool {
    private DesktopThemeTool() {}

    public static String styleClass(String value) {
        return "jhoster-theme-" + switch (value == null ? "" : value.trim().toLowerCase(Locale.ROOT)) {
            case "dark" -> "dark";
            case "turkuaz" -> "turkuaz";
            default -> "light";
        };
    }

    public static void apply(Scene scene) {
        scene.getRoot().getStyleClass().removeAll("jhoster-theme-light", "jhoster-theme-dark", "jhoster-theme-turkuaz");
        scene.getRoot().getStyleClass().add(styleClass(System.getProperty("jhoster.theme", "light")));
    }
}
