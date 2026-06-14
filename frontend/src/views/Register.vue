<template>
  <div class="auth-page">
    <el-card class="auth-card">
      <h2>用户注册</h2>

      <el-form :model="form" label-width="90px">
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

        <el-form-item label="确认密码">
          <el-input
            v-model="form.confirm_password"
            type="password"
            placeholder="请再次输入密码"
            show-password
          />
        </el-form-item>

        <el-form-item label="手机号">
          <el-input v-model="form.phone" placeholder="请输入手机号，可选" />
        </el-form-item>

        <el-form-item label="邮箱">
          <el-input v-model="form.email" placeholder="请输入邮箱，可选" />
        </el-form-item>

        <el-form-item>
          <el-button type="primary" @click="handleRegister">注册</el-button>
          <el-button @click="$router.push('/login')">去登录</el-button>
          <el-button text @click="$router.push('/')">返回首页</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { registerApi } from '../api/auth'

const router = useRouter()

const form = reactive({
  username: '',
  password: '',
  confirm_password: '',
  phone: '',
  email: ''
})

const handleRegister = async () => {
  if (!form.username || !form.password || !form.confirm_password) {
    ElMessage.warning('请填写完整注册信息')
    return
  }

  if (form.password !== form.confirm_password) {
    ElMessage.warning('两次密码输入不一致')
    return
  }

  await registerApi(form)
  ElMessage.success('注册成功，请登录')
  router.push('/login')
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
  width: 470px;
}

h2 {
  text-align: center;
  margin-bottom: 24px;
}
</style>