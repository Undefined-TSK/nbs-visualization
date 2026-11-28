import { useRef, useState } from 'react'
import {
  Avatar,
  Button,
  Card,
  CardHeader,
  Field,
  Input,
  InteractionTag,
  InteractionTagPrimary,
  InteractionTagSecondary,
  MessageBar,
  MessageBarBody,
  MessageBarTitle,
  Radio,
  RadioGroup,
  Select,
  Option,
  OptionGroup,
  Spinner,
  TagGroup,
  Textarea,
} from '@fluentui/react-components'
import {
  LocationRegular,
  AddRegular,
  CheckmarkCircleRegular,
} from '@fluentui/react-icons'
import { useUserCenterStyles } from './UserCenter.styles'

// MBTI 16 型，按官方气质分组（来源：MBTI 官方分类）
const MBTI_GROUPS: { label: string; options: string[] }[] = [
  { label: '分析家 (NT)', options: ['INTJ', 'INTP', 'ENTJ', 'ENTP'] },
  { label: '外交家 (NF)', options: ['INFJ', 'INFP', 'ENFJ', 'ENFP'] },
  { label: '守护者 (SJ)', options: ['ISTJ', 'ISFJ', 'ESTJ', 'ESFJ'] },
  { label: '探险家 (SP)', options: ['ISTP', 'ISFP', 'ESTP', 'ESFP'] },
]

type Gender = '' | 'male' | 'female'

interface SaveToast {
  id: number
  tone: 'success' | 'error'
  title: string
  body?: string
}

const MAX_NICKNAME = 20
const MAX_SIGNATURE = 60
const MAX_INTERESTS = 12

export default function UserCenter() {
  const styles = useUserCenterStyles()
  const fileRef = useRef<HTMLInputElement>(null)

  // —— 真实受控状态，演示数据明确标注（非真实用户数据）——
  const [nickname, setNickname] = useState('司南')
  const [avatarUrl, setAvatarUrl] = useState<string | undefined>(undefined)
  const [signature, setSignature] = useState('把每天记下来，让生活被看见。')
  const [gender, setGender] = useState<Gender>('female')
  const [age, setAge] = useState<string>('')
  const [mbti, setMbti] = useState<string>('')
  const [location, setLocation] = useState<string>('')
  const [locating, setLocating] = useState(false)
  const [locationError, setLocationError] = useState<string | undefined>(undefined)
  const [interests, setInterests] = useState<string[]>(['摄影', '咖啡', '独立音乐'])
  const [interestDraft, setInterestDraft] = useState('')
  const [toast, setToast] = useState<SaveToast | null>(null)

  const showToast = (tone: 'success' | 'error', title: string, body?: string) => {
    const id = Date.now()
    setToast({ id, tone, title, body })
    window.setTimeout(() => {
      setToast((cur) => (cur && cur.id === id ? null : cur))
    }, 3200)
  }

  // —— 头像：Electron 渲染进程可用文件选择；未上传时用昵称首字母（Avatar name 供读屏）——
  const displayName = nickname.trim() || '未命名用户'

  const onPickAvatar = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return
    if (!file.type.startsWith('image/')) {
      showToast('error', '头像格式不正确', '请选择图片文件（PNG / JPG 等）。')
      return
    }
    setAvatarUrl(URL.createObjectURL(file))
  }

  // —— 定位：模拟获取（无真实地理后端），覆盖加载 / 成功 / 错误状态 ——
  const onRelocate = () => {
    if (locating) return
    setLocating(true)
    setLocationError(undefined)
    window.setTimeout(() => {
      // 演示用：约 75% 成功，重复点击可触发错误态以验证错误路径
      const ok = Math.random() < 0.75
      setLocating(false)
      if (ok) {
        setLocation('中国 · 浙江省 · 杭州市 · 西湖区')
      } else {
        setLocationError('获取位置失败，请检查系统定位权限或稍后重试。')
      }
    }, 1200)
  }

  // —— 兴趣：便签式，可添加 / 删除 ——
  const addInterest = () => {
    const value = interestDraft.trim()
    if (!value) return
    if (interests.includes(value)) {
      showToast('error', '该兴趣已存在')
      setInterestDraft('')
      return
    }
    if (interests.length >= MAX_INTERESTS) {
      showToast('error', `兴趣最多添加 ${MAX_INTERESTS} 个`)
      return
    }
    setInterests((prev) => [...prev, value])
    setInterestDraft('')
  }

  const dismissInterest = (value: string) =>
    setInterests((prev) => prev.filter((i) => i !== value))

  const onSave = () => {
    // 真实保存应走 IPC/持久化；MVP 演示仅给成功反馈，不写假数据落库
    showToast('success', '资料已保存', '（演示：未连接持久化后端）')
  }

  const onReset = () => {
    setNickname('司南')
    setAvatarUrl(undefined)
    setSignature('把每天记下来，让生活被看见。')
    setGender('female')
    setAge('')
    setMbti('')
    setLocation('')
    setLocationError(undefined)
    setInterests(['摄影', '咖啡', '独立音乐'])
    setInterestDraft('')
    setToast(null)
  }

  return (
    <div className={styles.page}>
      <input ref={fileRef} type="file" accept="image/*" hidden onChange={onPickAvatar} />

      <Card className={styles.identityCard}>
        <div className={styles.identityRow}>
          <Avatar
            name={displayName}
            image={avatarUrl ? { src: avatarUrl } : undefined}
            color="colorful"
            size={72}
            aria-label={displayName}
          />
          <div className={styles.identityMeta}>
            <h1 className={styles.pageTitle}>用户中心</h1>
            <p className={styles.pageSubtitle}>
              这是你的活档案——AI 基于这里了解你，全部选填，随时可改。
            </p>
          </div>
          <Button
            className={styles.avatarAction}
            appearance="subtle"
            onClick={() => fileRef.current?.click()}
          >
            更换头像
          </Button>
        </div>
      </Card>

      <Card className={styles.sectionCard}>
        <CardHeader
          header={<span className={styles.sectionTitle}>基础信息</span>}
          description={<span className={styles.sectionDesc}>展示在你的资料页与对话问候中</span>}
        />
        <div className={styles.fieldGrid}>
          <Field label="昵称" hint={`${nickname.length}/${MAX_NICKNAME}`} className={styles.field}>
            <Input
              value={nickname}
              onChange={(_, data) => setNickname(data.value.slice(0, MAX_NICKNAME))}
              placeholder="给自己起个名字"
              aria-label="昵称"
            />
          </Field>
          <Field label="个性签名" hint={`${signature.length}/${MAX_SIGNATURE}`} className={styles.field}>
            <Textarea
              value={signature}
              onChange={(_, data) => setSignature(data.value.slice(0, MAX_SIGNATURE))}
              placeholder="一句话介绍你自己"
              aria-label="个性签名"
              resize="vertical"
            />
          </Field>
        </div>
      </Card>

      <Card className={styles.sectionCard}>
        <CardHeader
          header={<span className={styles.sectionTitle}>资料卡</span>}
          description={
            <span className={styles.sectionDesc}>
              帮助 AI 更懂你；全部选填，不填不影响任何功能。
            </span>
          }
        />

        <div className={styles.fieldGrid}>
          <Field label="性别" className={styles.field}>
            <RadioGroup
              value={gender}
              onChange={(_, data) => setGender(data.value as Gender)}
              layout="horizontal"
            >
              <Radio value="male" label="男" />
              <Radio value="female" label="女" />
            </RadioGroup>
          </Field>

          <Field
            label="年龄"
            hint="选填，仅用于画像，不会做任何推断"
            className={styles.field}
          >
            <Input
              type="number"
              min={0}
              max={120}
              value={age}
              onChange={(_, data) => setAge(data.value)}
              placeholder="选填"
              aria-label="年龄"
            />
          </Field>

          <Field label="MBTI" hint="选填，16 型任选" className={styles.field}>
            <Select
              value={mbti}
              onChange={(_, data) => setMbti(data.value ?? '')}
              aria-label="MBTI"
            >
              <Option value="">不设置</Option>
              {MBTI_GROUPS.map((g) => (
                <OptionGroup key={g.label} label={g.label}>
                  {g.options.map((o) => (
                    <Option key={o} value={o}>
                      {o}
                    </Option>
                  ))}
                </OptionGroup>
              ))}
            </Select>
          </Field>

          <Field
            label="详细位置"
            hint={
              <span className={styles.locationHint}>
                位置信息仅用于为你提供当地天气，不会用于其他用途，也不会与第三方共享。
              </span>
            }
            validationMessage={locationError}
            validationState={locationError ? 'error' : undefined}
            className={styles.field}
          >
            <div className={styles.locationRow}>
              <Input
                value={location}
                readOnly
                placeholder="尚未获取位置"
                aria-label="当前位置"
                contentBefore={<LocationRegular />}
              />
              <Button
                appearance="primary"
                icon={locating ? undefined : <LocationRegular />}
                disabled={locating}
                onClick={onRelocate}
                aria-label="重新获取定位"
              >
                {locating ? (
                  <span className={styles.locatingLabel}>
                    <Spinner size="extra-tiny" />
                    定位中
                  </span>
                ) : (
                  '重新获取'
                )}
              </Button>
            </div>
          </Field>

          <Field
            label="兴趣"
            hint={`便签式管理，最多 ${MAX_INTERESTS} 个；点击标签右上角可移除`}
            className={`${styles.field} ${styles.fieldFull}`}
          >
            <div className={styles.interestsBlock}>
              {interests.length === 0 ? (
                <div className={styles.interestsEmpty}>还没有兴趣，添加第一个吧。</div>
              ) : (
                <TagGroup onDismiss={(_, data) => dismissInterest(String(data.value))}>
                  {interests.map((item) => (
                    <InteractionTag value={item} key={item}>
                      <InteractionTagPrimary>{item}</InteractionTagPrimary>
                      <InteractionTagSecondary aria-label={`移除兴趣：${item}`} />
                    </InteractionTag>
                  ))}
                </TagGroup>
              )}
              <div className={styles.interestAddRow}>
                <Input
                  value={interestDraft}
                  onChange={(_, data) => setInterestDraft(data.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter') {
                      e.preventDefault()
                      addInterest()
                    }
                  }}
                  placeholder="输入兴趣，回车或点击添加"
                  aria-label="添加兴趣"
                />
                <Button
                  appearance="secondary"
                  icon={<AddRegular />}
                  onClick={addInterest}
                  disabled={!interestDraft.trim() || interests.length >= MAX_INTERESTS}
                >
                  添加
                </Button>
              </div>
            </div>
          </Field>
        </div>
      </Card>

      <div className={styles.actionsRow}>
        <Button appearance="primary" icon={<CheckmarkCircleRegular />} onClick={onSave}>
          保存
        </Button>
        <Button appearance="secondary" onClick={onReset}>
          重置
        </Button>
      </div>

      {toast && (
        <div className={styles.toast} role="status" aria-live="polite">
          <MessageBar intent={toast.tone}>
            <MessageBarBody>
              <MessageBarTitle>{toast.title}</MessageBarTitle>
              {toast.body && <div>{toast.body}</div>}
            </MessageBarBody>
          </MessageBar>
        </div>
      )}
    </div>
  )
}

// 让样式 hook 也被使用（防止 tree-shaking 警告）
export { useUserCenterStyles }
