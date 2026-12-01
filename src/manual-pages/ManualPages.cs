using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Text.RegularExpressions;
using BepInEx;
using UnityEngine;

namespace ManualPages
{
    [BepInPlugin("com.ptbr.databasedetective.manual", "Manual PT-BR Pages", "1.0.0")]
    public class ManualPagesPlugin : BaseUnityPlugin
    {
        private readonly HashSet<int> done = new HashSet<int>();
        private string dir;
        private static readonly Regex NameRx = new Regex(@"^\d-\d$");
        private static readonly Regex WarrantRx = new Regex(@"^\d{1,2}$");

        private void Awake()
        {
            dir = Path.Combine(Path.GetDirectoryName(System.Reflection.Assembly.GetExecutingAssembly().Location), "manual");
            Logger.LogInfo("[Manual] pasta: " + dir);
            StartCoroutine(Loop());
        }

        private IEnumerator Loop()
        {
            yield return new WaitForSecondsRealtime(3f);
            while (true)
            {
                try
                {
                    var all = Resources.FindObjectsOfTypeAll<Texture2D>();
                    foreach (var t in all)
                    {
                        if (t == null) continue;
                        string fileName = null;
                        if (NameRx.IsMatch(t.name) && t.width == 1000) fileName = t.name + ".png";
                        else if (WarrantRx.IsMatch(t.name) && ((t.width == 1024 && t.height == 879) || (t.width == 2048 && t.height == 1757))) fileName = "w" + t.name + ".png";
                        if (fileName == null) continue;
                        int id = System.Runtime.CompilerServices.RuntimeHelpers.GetHashCode(t);
                        if (done.Contains(id)) continue;
                        string p = Path.Combine(dir, fileName);
                        if (!File.Exists(p)) { done.Add(id); continue; }
                        byte[] bytes = File.ReadAllBytes(p);
                        bool ok = ImageConversion.LoadImage(t, bytes, false);
                        done.Add(id);
                        Logger.LogInfo("[Manual] " + t.name + " substituida: " + ok + " (" + t.width + "x" + t.height + ")");
                    }
                }
                catch (Exception e) { Logger.LogWarning("[Manual] " + e.Message); }
                yield return new WaitForSecondsRealtime(2f);
            }
        }
    }
}

