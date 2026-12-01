using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text;
using BepInEx;
using TMPro;
using UnityEngine;
using UnityEngine.UIElements;

namespace TextDump
{
    [BepInPlugin("com.local.textdump", "Text Dump", "1.1.0")]
    public class TextDumpPlugin : BaseUnityPlugin
    {
        private readonly HashSet<string> seen = new HashSet<string>();
        private string path;
        private void Awake()
        {
            path = Path.Combine(Paths.BepInExRootPath, "dump_texts2.txt");
            StartCoroutine(Loop());
        }
        private void Add(StringBuilder sb, string kind, string s)
        {
            if (string.IsNullOrEmpty(s) || s.Length < 2) return;
            if (seen.Add(s)) sb.Append(kind).Append("\t").Append(s.Replace("\r", "").Replace("\n", "\\n")).Append("\n");
        }
        private IEnumerator Loop()
        {
            while (true)
            {
                yield return new WaitForSecondsRealtime(1.5f);
                var sb = new StringBuilder();
                try
                {
                    foreach (var t in UnityEngine.Object.FindObjectsByType<TMP_Text>(FindObjectsInactive.Include, FindObjectsSortMode.None))
                        if (t != null) Add(sb, "TMP", t.text);
                    foreach (var t in UnityEngine.Object.FindObjectsByType<UnityEngine.UI.Text>(FindObjectsInactive.Include, FindObjectsSortMode.None))
                        if (t != null) Add(sb, "UGUI", t.text);
                    foreach (var d in UnityEngine.Object.FindObjectsByType<UIDocument>(FindObjectsInactive.Include, FindObjectsSortMode.None))
                    {
                        if (d == null || d.rootVisualElement == null) continue;
                        foreach (var te in d.rootVisualElement.Query<TextElement>().ToList())
                            Add(sb, "UITK", te.text);
                    }
                }
                catch (Exception e) { Logger.LogWarning("dump: " + e.Message); }
                if (sb.Length > 0) File.AppendAllText(path, sb.ToString(), new UTF8Encoding(false));
            }
        }
    }
}