import java.io.IOException;
import java.nio.file.*;
import java.util.*;
import javax.tools.*;

// Each submission gets its own class output and no judge-provided support code.
public class CheckArchive {
    public static void main(String[] args) throws IOException {
        JavaCompiler compiler = ToolProvider.getSystemJavaCompiler();
        int total = 0;
        int passed = 0;
        Path output = Files.createTempDirectory("archive-compile-");
        try (var files = Files.walk(Path.of("leetcode"));
             var manager = compiler.getStandardFileManager(null, Locale.ROOT, null)) {
            for (var file : files.filter(f -> f.toString().endsWith(".java")).sorted().toList()) {
                var diagnostics = new DiagnosticCollector<JavaFileObject>();
                var flags = List.of("--release", "25", "-proc:none", "-classpath", output.toString(),
                        "-d", output.resolve(Integer.toString(total++)).toString());
                Path treeNode = file.resolveSibling("TreeNode.java");
                var units = Files.exists(treeNode) && !treeNode.equals(file)
                        ? manager.getJavaFileObjects(file, treeNode)
                        : manager.getJavaFileObjects(file);
                if (compiler.getTask(null, manager, diagnostics, flags, null, units).call()) {
                    passed++;
                } else {
                    var first = diagnostics.getDiagnostics().stream()
                            .filter(d -> d.getKind() == Diagnostic.Kind.ERROR).findFirst().orElseThrow();
                    System.out.println(file + "\t" + first.getCode() + "\t" +
                            first.getMessage(Locale.ROOT).replace('\n', ' ').strip());
                }
            }
        } finally {
            try (var paths = Files.walk(output)) {
                for (var path : paths.sorted(Comparator.reverseOrder()).toList()) Files.delete(path);
            }
        }
        System.out.printf("Compilation with local helpers: %d/%d Java files%n", passed, total);
        if (passed != total) System.exit(1);
    }
}
