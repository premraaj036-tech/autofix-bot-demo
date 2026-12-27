import java.util.List;
import java.util.ArrayList;
import java.io.IOException;

public class Test {
    public static void main(String[] args) {
        List<String> names = new ArrayList<String>();
        names.add("Alice");
        names.add("Bob");

        boolean found = false;
        for (String n : names) {
            if (n.equals("Bob") == true) {
                found = true;
            }
        }

        if (found) {
            ;
        }

        System.out.println("Found: " + found);
    }
}
