import java.io.FileOutputStream;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.util.List;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class Clean extends HttpServlet {
    private Connection conn;
    private static final List<String> ALLOWED = List.of("uptime", "df");

    protected void doGet(HttpServletRequest req, HttpServletResponse resp) throws java.io.IOException {
        try {
            long id = Long.parseLong(req.getParameter("id"));

            PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE id = ?");
            ps.setLong(1, id);
            ps.executeQuery();

            String cmd = req.getParameter("cmd");
            if (ALLOWED.contains(cmd)) {
                new ProcessBuilder(cmd).start();
            }

            Path base = Paths.get("/var/data").toRealPath();
            Path target = base.resolve(req.getParameter("f")).normalize();
            if (target.startsWith(base)) {
                new FileOutputStream(target.toFile());
            }

            resp.setContentType("application/json");
            resp.getWriter().write("{\"ok\":true}");
        } catch (Exception e) {
            throw new java.io.IOException(e);
        }
    }
}
