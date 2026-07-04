/**
 * SpaceMatch AI · Phase 4 · Layout Selection Screen (React Native)
 * Role: 💻 Frontend / 🕶️ AR Engineer
 *
 * Consumes the /layouts NDJSON stream: shows skeletons immediately,
 * then fills each of the 3 layout cards as they arrive — matching the
 * "先回骨架、漸進出圖" strategy locked in Phase 3.
 */
import React, { useCallback, useState } from 'react';
import { View, Text, FlatList, Pressable, StyleSheet, ActivityIndicator } from 'react-native';

type Layout = { id: string; style: string; summary: string; preview_url: string };
type RoomModel = { model_id: string; width_m: number; length_m: number; height_m: number };

const API = 'https://api.spacematch.ai';

async function* readNdjson(res: Response): AsyncGenerator<any> {
  const reader = res.body!.getReader();
  const decoder = new TextDecoder();
  let buf = '';
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true });
    const lines = buf.split('\n');
    buf = lines.pop() ?? '';
    for (const line of lines) if (line.trim()) yield JSON.parse(line);
  }
}

export default function LayoutScreen({ transcript, room }: { transcript: string; room: RoomModel }) {
  const [layouts, setLayouts] = useState<(Layout | null)[]>([]);
  const [loading, setLoading] = useState(false);

  const generate = useCallback(async () => {
    setLoading(true);
    setLayouts([]);
    try {
      const res = await fetch(`${API}/layouts`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ transcript, room, n: 3 }),
      });
      for await (const msg of readNdjson(res)) {
        if (msg.event === 'skeleton') setLayouts(Array(msg.count).fill(null));
        else if (msg.event === 'layout')
          setLayouts((prev) => {
            const next = [...prev];
            next[msg.index] = msg.layout;
            return next;
          });
        else if (msg.event === 'cached') setLayouts(msg.layouts);
      }
    } finally {
      setLoading(false);
    }
  }, [transcript, room]);

  return (
    <View style={styles.wrap}>
      <Text style={styles.h1}>選擇你的佈局</Text>
      <Text style={styles.sub}>“{transcript}”</Text>

      <FlatList
        data={layouts}
        keyExtractor={(item, i) => item?.id ?? `skeleton-${i}`}
        renderItem={({ item }) =>
          item ? (
            <Pressable style={styles.card}>
              <Text style={styles.style}>{item.style}</Text>
              <Text style={styles.summary}>{item.summary}</Text>
            </Pressable>
          ) : (
            <View style={[styles.card, styles.skeleton]}>
              <ActivityIndicator color="#39d0c8" />
              <Text style={styles.summary}>生成中…</Text>
            </View>
          )
        }
      />

      <Pressable style={styles.cta} onPress={generate} disabled={loading}>
        <Text style={styles.ctaText}>{loading ? '生成中…' : '生成 3 版佈局'}</Text>
      </Pressable>
    </View>
  );
}

const styles = StyleSheet.create({
  wrap: { flex: 1, backgroundColor: '#0b0f1a', padding: 20 },
  h1: { color: '#e8edf7', fontSize: 22, fontWeight: '800' },
  sub: { color: '#9aa7c2', marginBottom: 16 },
  card: { backgroundColor: '#121829', borderColor: '#25314f', borderWidth: 1, borderRadius: 14, padding: 16, marginBottom: 10 },
  skeleton: { flexDirection: 'row', alignItems: 'center', gap: 10, opacity: 0.7 },
  style: { color: '#39d0c8', fontWeight: '700', fontSize: 16 },
  summary: { color: '#9aa7c2', marginTop: 4 },
  cta: { backgroundColor: '#6c8cff', borderRadius: 12, padding: 14, alignItems: 'center', marginTop: 8 },
  ctaText: { color: '#06101f', fontWeight: '800' },
});
