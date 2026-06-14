<template>
  <div class="auth-page">
    <el-card class="auth-card">
      <h2>用户登录</h2>

      <el-form :model="form" label-width="80px">
        <el-form-item label="用户名">
          <el-input v-model="form.username" placeholder="请输入用户名" />
        </el-form-item>

        <el-form-item label="密码">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="请输入密码"
            show-password
          />
        </el-form-item>

        <el-form-item>
          <el-button type="primary" @click="handleLogin">登录</el-button>
          <el-button @click="$router.push('/register')">去注册</el-button>
          <el-button text @click="$router.push('/')">返回首页</el-button>
        </el-form-item>
      </el-form>

      <div class="tips">
        测试账号：test002 管理员 / test003、test004 普通用户
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../store/user'

const router = useRouter()
const userStore = useUserStore()

const form = reactive({
  username: '',
  password: ''
})

const handleLogin = async () => {
  if (!form.username || !form.password) {
    ElMessage.warning('请输入用户名和密码')
    return
  }

  await userStore.login(form)
  ElMessage.success('登录成功')
  router.push('/')
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f5f7fa;
}

.auth-card {
  width: 430px;
}

h2 {
  text-align: center;
  margin-bottom: 24px;
}

.tips {
  margin-top: 10px;
  font-size: 13px;
  color: #888;
  text-align: center;
}
</style>