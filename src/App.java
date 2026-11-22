import doanso.net.GameServer;
import doanso.ui.ClientUI;
import javax.swing.SwingUtilities;

public class App {
    public static void main(String[] args) throws Exception {
        if (args.length > 0 && "client".equalsIgnoreCase(args[0])) {
            SwingUtilities.invokeLater(ClientUI::new);
            return;
        }
        if (args.length > 0 && "server".equalsIgnoreCase(args[0])) {
            GameServer.main(new String[0]);
            return;
        }
        // Mặc định khi bấm Run trên App.java: mở sẵn 2 cửa sổ ClientUI và khởi chạy GameServer tại cổng 8888
        SwingUtilities.invokeLater(ClientUI::new);
        SwingUtilities.invokeLater(ClientUI::new);
        GameServer.main(args);
    }
}
