import java.applet.Applet;
import java.awt.*;

public class GraphicsMethods extends Applet {

    String s = new String();
    String s1 = new String(), s2 = new String();

    Font f1 = new Font("Courier New", Font.BOLD, 20);

    public void paint(Graphics ga) {

        ga.setFont(f1);
        ga.setColor(Color.blue);
        ga.drawString("Illustration of methods of Graphics Class", 200, 520);

        Font f2 = ga.getFont();
        s = f2.toString();
        ga.drawString(s, 5, 540);

        ga.setColor(Color.green);
        Color col = ga.getColor();
        s2 = col.toString();
        ga.drawString(s2, 5, 560);

        ga.fillRect(160, 500, 70, 90);
        ga.drawRect(160, 5, 60, 60);
        ga.drawOval(10, 120, 155, 95);

        ga.setColor(Color.yellow);
        ga.fillOval(700, 140, 50, 150);

        ga.setColor(Color.black);
        ga.drawLine(380, 100, 200, 180);
        ga.drawArc(400, 150, 180, 280, 90, 70);

        int[] x2 = {200, 120, 280, 240};
        int[] y2 = {260, 370, 370, 270};

        ga.setColor(Color.blue);
        ga.fillPolygon(x2, y2, 4);

        ga.setColor(Color.red);
        ga.drawRect(15, 15, 30, 50);

        FontMetrics f3 = ga.getFontMetrics();
        s1 = f3.toString();
        ga.drawString(s1, 5, 580);

        ga.setColor(Color.magenta);
        ga.fillRoundRect(510, 400, 90, 80, 20, 20);
    }
}

/*
<applet code="GraphicsMethods.class" width=900 height=650>
</applet>
*/
