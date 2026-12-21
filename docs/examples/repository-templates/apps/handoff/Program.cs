using System.Text.Json;
using System.Text.RegularExpressions;

// Nur eine lokale Simulation. / Local simulation only.
internal static class Program
{
    private const int Limit = 65536;
    private static readonly JsonDocumentOptions Options = new()
    {
        AllowDuplicateProperties = false,
        MaxDepth = 5
    };

    private static int Main(string[] args)
    {
        if (args is ["--self-test"])
        {
            SelfTest();
            Console.WriteLine("Tests bestanden. / Tests passed.");
            return 0;
        }
        if (args is not [var file] || !file.EndsWith(".json", StringComparison.OrdinalIgnoreCase))
        {
            Console.Error.WriteLine("Aufruf / Usage: dotnet run -- examples/accept.json");
            return 2;
        }
        try
        {
            using var stream = File.OpenRead(file);
            byte[] data = new byte[Limit + 1];
            int length = stream.ReadAtLeast(data, data.Length, throwOnEndOfStream: false);
            Console.WriteLine(Replay(data.AsMemory(0, length)));
            return 0;
        }
        catch (Exception e) when (e is IOException or UnauthorizedAccessException or ArgumentException or NotSupportedException)
        {
            Console.Error.WriteLine("Lokale Datei nicht lesbar. / Cannot read local file.");
        }
        catch (Exception e) when (e is InvalidDataException or JsonException or InvalidOperationException)
        {
            Console.Error.WriteLine("Übergabe ungültig. Prüfe Datei, Rolle und Reihenfolge. / Invalid handoff. Check file, role and order.");
        }
        return 2;
    }

    private static JsonElement Field(JsonElement obj, string name, JsonValueKind kind)
    {
        if (obj.ValueKind != JsonValueKind.Object || obj.GetPropertyCount() != 2 ||
            !obj.TryGetProperty(name, out var value) || value.ValueKind != kind)
            throw new InvalidDataException();
        return value;
    }

    private static string Replay(ReadOnlyMemory<byte> data)
    {
        if (data.Length > Limit) throw new InvalidDataException();
        using var document = JsonDocument.Parse(data, Options);
        var root = document.RootElement;
        string task = Field(root, "task", JsonValueKind.String).GetString()!;
        var steps = Field(root, "steps", JsonValueKind.Array);
        if (!Regex.IsMatch(task, @"\AINV-[0-9]{1,8}\z") || steps.GetArrayLength() != 2)
            throw new InvalidDataException();

        string state = "draft";
        var log = new List<object>();
        foreach (var step in steps.EnumerateArray())
        {
            string role = Field(step, "role", JsonValueKind.String).GetString()!;
            string action = Field(step, "action", JsonValueKind.String).GetString()!;
            string before = state;
            state = (before, role, action) switch
            {
                ("draft", "operator", "submit") => "pending",
                ("pending", "reviewer", "accept") => "accepted",
                ("pending", "reviewer", "reject") => "rejected",
                ("pending", "operator", "abort") => "aborted",
                _ => throw new InvalidDataException()
            };
            log.Add(new { number = log.Count + 1, role, action, before, after = state });
        }
        return JsonSerializer.Serialize(new { task, state, log });
    }

    private static void SelfTest()
    {
        const string open = """{"task":"INV-104","steps":[{"role":"operator","action":"submit"}""";
        const string end = """,{"role":"reviewer","action":"accept"}]}""";
        string accepted = open + end;
        string rejected = accepted.Replace("accept", "reject");
        string aborted = accepted.Replace("reviewer", "operator").Replace("accept", "abort");
        static string Run(string text) => Replay(System.Text.Encoding.UTF8.GetBytes(text));

        foreach (var (test, expected) in new[] { (accepted, "accepted"), (rejected, "rejected"), (aborted, "aborted") })
        {
            using var result = JsonDocument.Parse(Run(test));
            var record = result.RootElement;
            var log = record.GetProperty("log");
            if (record.GetProperty("state").GetString() != expected || log.GetArrayLength() != 2 ||
                log[0].GetProperty("before").GetString() != "draft" || log[0].GetProperty("after").GetString() != "pending" ||
                log[1].GetProperty("before").GetString() != "pending" || log[1].GetProperty("after").GetString() != expected)
                throw new Exception("Testfehler / Test failure");
        }
        foreach (string invalid in new[] {
            "", "{}", open + "]}", accepted.Replace("reviewer", "operator"), accepted.Replace("submit", "accept"),
            accepted.Replace("accept", "abort"), accepted.Replace("operator", "reviewer"), accepted.Replace("INV", "cmd"),
            accepted.Replace("INV-104", "INV-1\\udabc"),
            accepted.Replace("INV-104", "INV-104\\n"), accepted.Replace("\"steps\"", "\"task\":\"INV-105\",\"steps\""),
            accepted.Replace("\"steps\"", "\"extra\":true,\"steps\""), accepted[..^2] + end, accepted.PadRight(Limit + 1)
        })
        {
            try { Run(invalid); }
            catch (Exception e) when (e is JsonException or InvalidDataException or InvalidOperationException) { continue; }
            throw new Exception("Ungültige Eingabe angenommen / Accepted invalid input");
        }
    }
}
