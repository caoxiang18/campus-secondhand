<template>
  <div class="page">
    <el-card class="home-card">
      <h1>校园二手交易系统</h1>
      <p class="subtitle">Campus Second-hand Trading System</p>

      <el-space wrap>
        <el-button type="primary" @click="$router.push('/login')">登录</el-button>
        <el-button @click="$router.push('/register')">注册</el-button>
        <el-button type="success" @click="$router.push('/publish')">发布商品</el-button>
        <el-button @click="$router.push('/my/products')">我的商品</el-button>
        <el-button @click="$router.push('/my/orders')">我的订单</el-button>
        <el-button @click="$router.push('/my/favorites')">我的收藏</el-button>
        <el-button type="warning" @click="$router.push('/admin')">后台管理</el-button>
      </el-space>

      <div v-if="userStore.isLogin" class="user-info">
        当前用户：{{ userStore.user?.username }}
        <span v-if="userStore.isAdmin">（管理员）</span>
        <el-button size="small" type="danger" plain @click="handleLogout">退出登录</el-button>
      </div>

      <div v-else class="user-info">
        当前未登录
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useUserStore } from '../store/user'

const router = useRouter()
const userStore = useUserStore()

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}
</script>

<style scoped>
.page {
  min-height: 100vh;
  padding: 60px;
  background: #f5f7fa;
}

.home-card {
  max-width: 900px;
  margin: 0 auto;
  padding: 20px;
}

h1 {
  margin-bottom: 8px;
}

.subtitle {
  color: #666;
  margin-bottom: 30px;
}

.user-info {
  margin-top: 30px;
  color: #333;
  display: flex;
  align-items: center;
  gap: 12px;
}
</style>