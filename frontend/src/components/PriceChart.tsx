import { useEffect, useRef } from "react";
import { createChart, ColorType, IChartApi, LineStyle } from "lightweight-charts";

export type Candle = {
  time: string; open: number; high: number; low: number; close: number; volume: number;
  sma50: number | null; sma200: number | null; rsi: number | null;
};

type Levels = { entry?: number | null; stop_loss?: number | null; target?: number | null; support?: number | null; resistance?: number | null };

const css = (v: string) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();

export default function PriceChart({ candles, levels }: { candles: Candle[]; levels?: Levels }) {
  const priceRef = useRef<HTMLDivElement>(null);
  const rsiRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!priceRef.current || !rsiRef.current || !candles.length) return;
    const base = {
      layout: { background: { type: ColorType.Solid, color: "transparent" }, textColor: css("--muted"), fontSize: 11 },
      grid: { vertLines: { color: css("--grid") }, horzLines: { color: css("--grid") } },
      rightPriceScale: { borderColor: css("--border") },
      timeScale: { borderColor: css("--border") },
      autoSize: true,
    };
    const up = css("--up"), down = css("--down");
    const chart: IChartApi = createChart(priceRef.current, base);
    const cs = chart.addCandlestickSeries({ upColor: up, downColor: down, borderVisible: false, wickUpColor: up, wickDownColor: down });
    cs.setData(candles.map(({ time, open, high, low, close }) => ({ time, open, high, low, close })));
    const vol = chart.addHistogramSeries({ priceScaleId: "vol", priceFormat: { type: "volume" } });
    chart.priceScale("vol").applyOptions({ scaleMargins: { top: 0.82, bottom: 0 } });
    vol.setData(candles.map((c) => ({ time: c.time, value: c.volume, color: c.close >= c.open ? up + "55" : down + "55" })));
    const s50 = chart.addLineSeries({ color: css("--accent"), lineWidth: 1, priceLineVisible: false, lastValueVisible: false });
    s50.setData(candles.filter((c) => c.sma50 !== null).map((c) => ({ time: c.time, value: c.sma50! })));
    const s200 = chart.addLineSeries({ color: css("--warn"), lineWidth: 1, priceLineVisible: false, lastValueVisible: false });
    s200.setData(candles.filter((c) => c.sma200 !== null).map((c) => ({ time: c.time, value: c.sma200! })));
    if (levels?.stop_loss) cs.createPriceLine({ price: levels.stop_loss, color: down, lineStyle: LineStyle.Dashed, lineWidth: 1, title: "SL" });
    if (levels?.target) cs.createPriceLine({ price: levels.target, color: up, lineStyle: LineStyle.Dashed, lineWidth: 1, title: "Target" });
    if (levels?.support) cs.createPriceLine({ price: levels.support, color: up, lineStyle: LineStyle.Dotted, lineWidth: 1, title: "Support" });
    if (levels?.resistance) cs.createPriceLine({ price: levels.resistance, color: down, lineStyle: LineStyle.Dotted, lineWidth: 1, title: "Resistance" });

    const rsiChart = createChart(rsiRef.current, { ...base, timeScale: { ...base.timeScale, visible: false } });
    const rs = rsiChart.addLineSeries({ color: css("--accent"), lineWidth: 1, priceLineVisible: false });
    rs.setData(candles.filter((c) => c.rsi !== null).map((c) => ({ time: c.time, value: c.rsi! })));
    rs.createPriceLine({ price: 70, color: down, lineStyle: LineStyle.Dotted, lineWidth: 1, title: "70" });
    rs.createPriceLine({ price: 30, color: up, lineStyle: LineStyle.Dotted, lineWidth: 1, title: "30" });

    chart.timeScale().fitContent();
    rsiChart.timeScale().fitContent();
    chart.timeScale().subscribeVisibleLogicalRangeChange((r) => r && rsiChart.timeScale().setVisibleLogicalRange(r));
    return () => { chart.remove(); rsiChart.remove(); };
  }, [candles, levels?.stop_loss, levels?.target, levels?.support, levels?.resistance]);

  return (
    <div>
      <div ref={priceRef} className="chart-main" />
      <div className="chart-label">RSI (14)</div>
      <div ref={rsiRef} className="chart-rsi" />
      <div className="legend"><i style={{ background: "var(--accent)" }} />SMA 50 <i style={{ background: "var(--warn)" }} />SMA 200</div>
    </div>
  );
}
