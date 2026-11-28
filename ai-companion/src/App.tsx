import { useState } from 'react'
import {
  FluentProvider,
  webLightTheme,
  webDarkTheme,
  Toolbar,
  Button,
} from '@fluentui/react-components'
import { WeatherSunnyRegular, WeatherMoon20Regular } from '@fluentui/react-icons'
import UserCenter from './components/UserCenter/UserCenter'
import { useAppStyles } from './appStyles'

export default function App() {
  const styles = useAppStyles()
  const [dark, setDark] = useState(false)

  return (
    <FluentProvider theme={dark ? webDarkTheme : webLightTheme}>
      <div className={styles.root}>
        <header className={styles.topbar}>
          <span className={styles.brand}>懂你的 AI 生活伴侣</span>
          <Toolbar size="small">
            <Button
              appearance="subtle"
              icon={dark ? <WeatherSunnyRegular /> : <WeatherMoon20Regular />}
              aria-label={dark ? '切换到浅色主题' : '切换到深色主题'}
              onClick={() => setDark((v) => !v)}
            >
              {dark ? '浅色' : '深色'}
            </Button>
          </Toolbar>
        </header>
        <main className={styles.content}>
          <UserCenter />
        </main>
      </div>
    </FluentProvider>
  )
}
