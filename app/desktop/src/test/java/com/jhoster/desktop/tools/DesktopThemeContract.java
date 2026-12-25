// Dosya Yolu: REPO_ROOT/app/desktop/src/test/java/com/jhoster/desktop/tools/DesktopThemeContract.java
// Amac: Native JavaFX CSS parser ve tema secim kontrati
// Modul - Test Java
// Version: 3.79.0
// Aciklama: JavaFX CSS parse-only, not a displayed Stage
// Bagimli Oldugu Katman: View | Test
package com.jhoster.desktop.tools;

import javafx.css.CssParser;
import javafx.css.Stylesheet;
import java.nio.file.Path;

public final class DesktopThemeContract {
    public static void main(String[] args) throws Exception {
        if (!DesktopThemeTool.styleClass("bad").equals("jhoster-theme-light")
            || !DesktopThemeTool.styleClass(" DARK ").equals("jhoster-theme-dark")
            || !DesktopThemeTool.styleClass("turkuaz").equals("jhoster-theme-turkuaz")) {
            throw new AssertionError("Theme mode resolution failed");
        }
        CssParser.errorsProperty().clear();
        Stylesheet sheet = new CssParser().parse(Path.of(args[0]).toUri().toURL());
        if (!CssParser.errorsProperty().isEmpty() || sheet.getRules().size() < 100) {
            throw new AssertionError(CssParser.errorsProperty());
        }
        System.out.println("NATIVE_JAVAFX_CSS_PARSE_PASS " + sheet.getRules().size() + " rules");
    }
}
