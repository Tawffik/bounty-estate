import java.io.FileOutputStream;
import java.sql.Connection;
import java.sql.ResultSet;
import java.sql.Statement;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class Vuln extends HttpServlet {
    private Connection conn;

    protected void doGet(HttpServletRequest req, HttpServletResponse resp) throws java.io.IOException {
        try {
            String id = req.getParameter("id");

            Statement st = conn.createStatement();
            ResultSet rs = st.executeQuery("SELECT * FROM users WHERE id=" + id); // planted:sql

            Runtime.getRuntime().exec(req.getParameter("cmd")); // planted:cmdi

            FileOutputStream out = new FileOutputStream("/var/data/" + req.getParameter("f")); // planted:path

            resp.getWriter().write(req.getParameter("q")); // planted:xss
        } catch (Exception e) {
            throw new java.io.IOException(e);
        }
    }
}
