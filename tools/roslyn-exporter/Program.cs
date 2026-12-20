// Real Roslyn (Microsoft.CodeAnalysis.CSharp) Semantic Exporter for doc-engine.
// Usage: dotnet run --project tools/roslyn-exporter -- <repo_path> <output_json_path>

using System.Text.Json;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

if (args.Length < 2)
{
    Console.Error.WriteLine("Usage: RoslynExporter <repo_path> <output_json_path>");
    return 1;
}

var repoPath = Path.GetFullPath(args[0]);
var outPath = Path.GetFullPath(args[1]);
if (!Directory.Exists(repoPath))
{
    Console.Error.WriteLine($"Repository path not found: {repoPath}");
    return 1;
}

var ignoreDirs = new HashSet<string>(StringComparer.OrdinalIgnoreCase)
{
    ".git", "bin", "obj", "node_modules", ".venv", "venv", "dist", "build"
};

var csFiles = Directory.EnumerateFiles(repoPath, "*.cs", SearchOption.AllDirectories)
    .Where(f => !Path.GetRelativePath(repoPath, f)
        .Split(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar)
        .Any(part => ignoreDirs.Contains(part)))
    .OrderBy(f => f, StringComparer.Ordinal)
    .ToList();

var trees = new List<(string RelPath, SyntaxTree Tree)>();
foreach (var file in csFiles)
{
    var code = File.ReadAllText(file);
    var rel = Path.GetRelativePath(repoPath, file).Replace('\\', '/');
    trees.Add((rel, CSharpSyntaxTree.ParseText(code, path: rel)));
}

var references = new List<MetadataReference>
{
    MetadataReference.CreateFromFile(typeof(object).Assembly.Location),
    MetadataReference.CreateFromFile(typeof(Enumerable).Assembly.Location),
    MetadataReference.CreateFromFile(typeof(Console).Assembly.Location),
};

var compilation = CSharpCompilation.Create(
    "DocEngineRoslynAnalysis",
    trees.Select(t => t.Tree),
    references,
    new CSharpCompilationOptions(OutputKind.DynamicallyLinkedLibrary));

var calls = new List<object>();
var inheritance = new List<object>();
var types = new List<object>();

foreach (var (rel, tree) in trees)
{
    var model = compilation.GetSemanticModel(tree);
    var root = tree.GetRoot();

    // Classes, interfaces, structs, records + inheritance/implements
    foreach (var typeDecl in root.DescendantNodes().OfType<TypeDeclarationSyntax>())
    {
        var typeName = typeDecl.Identifier.Text;
        var sym = model.GetDeclaredSymbol(typeDecl);
        if (sym is not null)
        {
            types.Add(new
            {
                file = rel,
                symbol = typeName,
                type = sym.ToDisplayString(SymbolDisplayFormat.MinimallyQualifiedFormat),
            });
        }
        if (typeDecl.BaseList is not null)
        {
            foreach (var baseType in typeDecl.BaseList.Types)
            {
                var baseSym = model.GetTypeInfo(baseType.Type).Type;
                var baseName = baseSym?.Name ?? baseType.Type.ToString();
                var kind = baseSym?.TypeKind == TypeKind.Interface ? "implements" : "extends";
                inheritance.Add(new
                {
                    file = rel,
                    @class = typeName,
                    @base = baseName,
                    kind,
                });
            }
        }
    }

    // Methods + resolved return types + invocation call graph
    foreach (var methodDecl in root.DescendantNodes().OfType<MethodDeclarationSyntax>())
    {
        var methodName = methodDecl.Identifier.Text;
        var methodSym = model.GetDeclaredSymbol(methodDecl);
        if (methodSym is not null)
        {
            types.Add(new
            {
                file = rel,
                symbol = methodName,
                type = methodSym.ReturnType.ToDisplayString(SymbolDisplayFormat.MinimallyQualifiedFormat),
            });
        }

        foreach (var inv in methodDecl.DescendantNodes().OfType<InvocationExpressionSyntax>())
        {
            var invSym = model.GetSymbolInfo(inv).Symbol as IMethodSymbol;
            if (invSym is null)
            {
                continue;
            }
            var calleeFile = invSym.Locations
                .FirstOrDefault(l => l.IsInSource)
                ?.SourceTree?.FilePath ?? "";
            calls.Add(new
            {
                caller_file = rel,
                caller = methodName,
                callee_file = calleeFile.Replace('\\', '/'),
                callee = invSym.Name,
            });
        }
    }
}

var exportObj = new
{
    analyzer = "roslyn",
    language = "csharp",
    file_count = csFiles.Count,
    calls,
    inheritance,
    types,
};

var parentDir = Path.GetDirectoryName(outPath);
if (!string.IsNullOrEmpty(parentDir))
{
    Directory.CreateDirectory(parentDir);
}
File.WriteAllText(outPath, JsonSerializer.Serialize(exportObj, new JsonSerializerOptions { WriteIndented = true }));
Console.WriteLine($"RoslynExporter: analyzed {csFiles.Count} C# file(s) -> {outPath}");
return 0;
