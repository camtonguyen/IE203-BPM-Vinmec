import { EMPTY, formatNumber } from '../lib/format.ts'

/** Dưới 5 quan sát thì con số chỉ để tham khảo. */
const SMALL_SAMPLE = 5

/** Nhãn "mẫu nhỏ" khi 0 < n < 5. */
export function SmallSample({ n }: { n: number }) {
  return n > 0 && n < SMALL_SAMPLE ? <span className="badge badge--warning sample__badge">mẫu nhỏ</span> : null
}

/** "n = 33", kèm nhãn "mẫu nhỏ" nếu cần. */
export function SampleSize({ n }: { n: number }) {
  return (
    <span className="sample">
      n = {n}
      <SmallSample n={n} />
    </span>
  )
}

/** Số lớn kèm đơn vị chữ nhỏ; không có số thì chỉ hiện "—". */
export function BigNumber(props: { value: number | null; digits?: number; unit: string }) {
  if (props.value === null) return EMPTY
  return (
    <>
      {formatNumber(props.value, props.digits)} <small>{props.unit}</small>
    </>
  )
}
